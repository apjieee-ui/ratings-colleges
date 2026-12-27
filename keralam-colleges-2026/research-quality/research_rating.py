#!/usr/bin/env python3
"""Research quality rating that anyone can repeat and check.

Steps, each of which can be run alone
  python3 research_rating.py fetch      read every paper from OpenAlex and write papers/<code>.csv
  python3 research_rating.py benchmark  read the 20 universities abroad and the world figures
  python3 research_rating.py rate       work out the ratings from the files alone, with no internet
  python3 research_rating.py verify --code TVE --sample 50
                                        compare the saved figures with OpenAlex today, and check that
                                        each DOI is registered under the same title at Crossref

Only the Python standard library is needed.
Set OPENALEX_MAILTO to your e-mail address to use the faster public queue. It is optional.
"""
import argparse, csv, datetime, difflib, json, os, random, re, statistics as S, sys, time
import urllib.error, urllib.parse as up, urllib.request as ur
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
Y0, Y1 = 2021, 2025
TYPES = ("article", "review", "conference-paper", "book-chapter")
COLS = ["openalex_id", "doi", "title", "year", "type", "published_in", "core_source", "citations",
        "citation_impact", "world_top_10_percent", "retracted", "affiliation_as_printed", "read_on"]
WEIGHT = {"impact": .40, "top10": .35, "core": .25}
CAP = 20            # highest citation impact counted for one paper, so that one paper cannot decide a rating
FIRM, LEAST = 50, 20    # papers needed for a firm rating, and for any rating
REMOVED = 100       # papers removed for each retracted paper
SEL = ("id,doi,title,publication_year,type,cited_by_count,fwci,citation_normalized_percentile,"
       "is_retracted,primary_location,authorships")
NOTICE = re.compile(r"(?i)(withdrawal|retraction|retraction notice|retraction note|withdrawn)[.:]?")      # notices, not papers
MAIL = re.compile(r"[\w.+-]+@[\w.-]+")


def get(url, params=None):
    if params:
        if os.environ.get("OPENALEX_MAILTO") and "openalex" in url:
            params = {**params, "mailto": os.environ["OPENALEX_MAILTO"]}
        url += "?" + up.urlencode(params)
    for i in range(6):
        try:
            return json.load(ur.urlopen(ur.Request(url, headers={"User-Agent": "KeralamResearchRating/1.0"}), timeout=90))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (400, 401, 403):
                raise SystemExit(f"{url}: {e.code} {e.read()[:300]!r}")
            err = e
        except Exception as e:
            err = e
        time.sleep(1.5 * 2 ** i)
    raise SystemExit(f"could not read {url}: {err}")


def works(filt):
    """Ordinary page numbers, one year at a time. OpenAlex allows this without a key, up to 10,000 papers a year."""
    out = []
    # OpenAlex leaves retracted papers out of an ordinary search, so they are asked for by name
    for y, state in [(y, s) for y in range(Y0, Y1 + 1) for s in ("false", "true")]:
        for p in range(1, 51):
            d = get("https://api.openalex.org/works", {"filter": f"{filt},publication_year:{y},is_retracted:{state},type:{'|'.join(TYPES)}",
                                                       "sort": "publication_date", "per-page": 200, "page": p, "select": SEL})
            out += d["results"]
            if len(d["results"]) < 200:
                break
        else:
            print("more than 10,000 papers in", y, "for", filt[:80], file=sys.stderr)
    return out


def row(w, printed, today):
    loc = w.get("primary_location") or {}
    src = loc.get("source") or {}
    p = w.get("citation_normalized_percentile") or {}
    return dict(openalex_id=w["id"].rsplit("/", 1)[-1], doi=(w["doi"] or "").replace("https://doi.org/", "").lower(),
                title=" ".join((w["title"] or "").split()), year=w["publication_year"], type=w["type"],
                published_in=src.get("display_name") or "", core_source="yes" if src.get("is_core") else "no",
                citations=w["cited_by_count"], citation_impact="" if w["fwci"] is None else round(w["fwci"], 3),
                world_top_10_percent="yes" if p.get("is_in_top_10_percent") else "no",
                retracted="yes" if w["is_retracted"] else "no",
                affiliation_as_printed=MAIL.sub("[e-mail removed]", " ".join(printed.split()))[:300], read_on=today)


def fetch_one(inst):
    today, seen = str(datetime.date.today()), {}
    rx = re.compile(inst["must_match"], re.I)
    asked = ([f"authorships.institutions.id:{inst['openalex_institution']}"] if inst["openalex_institution"]
             else [f'raw_affiliation_strings.search:"{x}"' for x in inst["search"]])
    for q in asked:
        for w in works(q):
            if not w["doi"] or NOTICE.fullmatch((w["title"] or "").strip()):
                continue
            # a paper counts only if an address printed on it names the institution
            s = next((x for a in w["authorships"] for x in a["raw_affiliation_strings"] if rx.search(x)), None)
            if s:
                seen[w["id"]] = row(w, s, today)
    best = {}                                       # one row for each DOI
    for r in seen.values():
        if r["doi"] not in best or int(r["citations"]) > int(best[r["doi"]]["citations"]):
            best[r["doi"]] = r
    rows = sorted(best.values(), key=lambda r: (r["year"], r["doi"]))
    with open(os.path.join(HERE, "papers", inst["code"] + ".csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    return inst["code"], len(rows)


def measures(rows):
    """The three measures and the index, from rows of a paper file."""
    good = [r for r in rows if r["retracted"] != "yes"]
    n = len(good)
    if not n:
        return None
    fw = [min(float(r["citation_impact"]), CAP) for r in good if r["citation_impact"] not in ("", None)]
    return dict(n=n, impact=sum(fw) / len(fw) if fw else 0.0,
                top10=sum(r["world_top_10_percent"] == "yes" for r in good) / n,
                core=sum(r["core_source"] == "yes" for r in good) / n)


def index(m, world):
    """World average = 1."""
    return WEIGHT["impact"] * m["impact"] + WEIGHT["top10"] * m["top10"] / world["top10"] + WEIGHT["core"] * m["core"] / world["core"]


def level(x, b):
    return 1 + sum(x >= s for s in (b["steps"]["2"], b["steps"]["3"], b["steps"]["4"], b["steps"]["5"]))


def benchmark():
    ty = "type:" + "|".join(TYPES)
    base = f"publication_year:{Y0}-{Y1},has_doi:true,{ty},is_retracted:false"
    count = lambda f: get("https://api.openalex.org/works", {"filter": f, "per-page": 1, "select": "id"})["meta"]["count"]
    n = count(base)
    world = {"papers": n, "impact": 1.0, "top10": count(base + ",citation_normalized_percentile.is_in_top_10_percent:true") / n, "core": count(base + ",primary_location.source.is_core:true") / n}
    out = []
    for u in json.load(open(os.path.join(HERE, "panel.json"))):
        b = base + f",authorships.institutions.id:{u['id']}"
        R = []
        for p in range(1, 6):                       # a fixed random sample of 1,000 papers
            R += get("https://api.openalex.org/works", {"filter": b, "sample": 1000, "seed": 7, "per-page": 200, "page": p, "select": SEL})["results"]
        m = measures([row(w, "", "") for w in R])
        out.append({**u, "papers": count(b), "sampled": len(R), **{k: round(m[k], 4) for k in ("impact", "top10", "core")}, "index": round(index(m, world), 4)})
        print(out[-1], flush=True)
    med = lambda g: round(S.median(x["index"] for x in out if x["group"] == g), 2)
    json.dump({"read_on": str(datetime.date.today()), "world": world,
               "steps": {"2": .4, "3": .8, "4": 1.2, "5": med("Established")}, "leading_median": med("Leading"), "universities": out},
              open(os.path.join(HERE, "benchmark.json"), "w"), indent=1)


def rate():
    b = json.load(open(os.path.join(HERE, "benchmark.json")))
    out = []
    for inst in json.load(open(os.path.join(HERE, "institutions.json"))):
        p = os.path.join(HERE, "papers", inst["code"] + ".csv")
        rows = list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []
        ret = sum(r["retracted"] == "yes" for r in rows)
        o = dict(code=inst["code"], institution=inst["institution"], papers=len(rows), retracted=ret)
        m = measures(rows)
        if m:
            kept = max(0.0, 1 - REMOVED * ret / len(rows))
            x = index(m, b["world"])
            o.update(citation_impact=round(m["impact"], 2), top_10_percent_share=round(m["top10"], 3), core_source_share=round(m["core"], 3),
                     index_before_retractions=round(x, 2), share_kept=round(kept, 3), index=round(x * kept, 2))
            if m["n"] >= LEAST:
                rnd, good = random.Random(7), [r for r in rows if r["retracted"] != "yes"]
                v = sorted(index(measures(rnd.choices(good, k=len(good))), b["world"]) * kept for _ in range(400))
                o.update(rating_before_retractions=level(round(x, 2), b), rating=level(round(x * kept, 2), b),
                         likely_low=level(round(v[20], 2), b), likely_high=level(round(v[379], 2), b), status="firm" if m["n"] >= FIRM else "provisional")
            else:
                o["status"] = f"not rated: fewer than {LEAST} papers"
        else:
            o["status"] = "not rated: no papers found"
        out.append(o)
    cols = ["code", "institution", "rating", "status", "likely_low", "likely_high", "papers", "citation_impact", "top_10_percent_share", "core_source_share",
            "index_before_retractions", "rating_before_retractions", "retracted", "share_kept", "index"]
    with open(os.path.join(HERE, "research-ratings.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(out)
    return out


def verify(code, sample):
    rows = list(csv.DictReader(open(os.path.join(HERE, "papers", code + ".csv"), encoding="utf-8")))
    pick = rows if not sample or sample >= len(rows) else random.Random(11).sample(rows, sample)
    live = {}
    for i in range(0, len(pick), 50):
        d = get("https://api.openalex.org/works", {"filter": "openalex:" + "|".join(r["openalex_id"] for r in pick[i:i + 50]), "per-page": 100, "select": SEL})
        live.update({w["id"].rsplit("/", 1)[-1]: row(w, "", "") for w in d["results"]})
    same = moved = gone = badname = noref = 0
    words = lambda s: re.sub(r"[^a-z0-9]+", " ", re.sub(r"<[^>]+>", "", s.lower())).strip()
    for r in pick:
        w = live.get(r["openalex_id"])
        if not w:
            gone += 1; print("not in OpenAlex now:", r["openalex_id"], r["doi"]); continue
        d = [k for k in ("doi", "year", "core_source", "world_top_10_percent", "retracted", "citations", "citation_impact") if str(w[k]) != r[k]]
        same, moved = same + (not d), moved + bool(d)
        c = get("https://api.crossref.org/works/" + up.quote(r["doi"], safe=""))
        if not c:
            noref += 1; continue                    # registered with another agency, or not registered
        t = " ".join((c["message"].get("title") or [""])[0].split())
        if difflib.SequenceMatcher(None, words(t), words(r["title"])).ratio() < .6 and words(t)[:25] not in words(r["title"]):
            badname += 1; print("title differs:", r["doi"], "|", r["title"][:70], "|", t[:70])
        time.sleep(.1)
    print(f"{code}: {len(pick)} papers checked. Unchanged in OpenAlex {same}, figures have moved since {moved}, not found {gone}. "
          f"Crossref: title differs {badname}, DOI not at Crossref {noref}.")
    return dict(code=code, checked=len(pick), same=same, moved=moved, gone=gone, title_differs=badname, not_at_crossref=noref)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("step", choices=["fetch", "benchmark", "rate", "verify"]); a.add_argument("--code"); a.add_argument("--sample", type=int, default=0)
    o = a.parse_args()
    if o.step == "fetch":
        os.makedirs(os.path.join(HERE, "papers"), exist_ok=True)
        L = [i for i in json.load(open(os.path.join(HERE, "institutions.json"))) if (i["search"] or i["openalex_institution"]) and (not o.code or i["code"] == o.code)]
        with ThreadPoolExecutor(6) as ex:
            for c, n in ex.map(fetch_one, L):
                print(c, n, flush=True)
    elif o.step == "benchmark":
        benchmark()
    elif o.step == "rate":
        for r in rate():
            print(r["code"], r.get("rating", "-"), r["status"], r["papers"], "papers")
    else:
        if not o.code:
            a.error("verify needs --code")
        verify(o.code, o.sample)
