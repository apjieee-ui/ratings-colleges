#!/usr/bin/env python3
"""Reads and checks the open data files that colleges publish.

Usage
  python3 keralam_reader.py --sites sites.csv --registers registers --out results.csv
  python3 keralam_reader.py --file my-college.csv --code TVE        (check a file before publishing it)

sites.csv has the columns: code, institution, website.
For each college the reader looks for keralam-data.csv in this order:
  1. <website>/keralam-data.csv
  2. any link on the home page whose address ends in keralam-data.csv
It obeys robots.txt, waits between requests, uses no password, and never works around a block.

Every value ends with one of these results:
  confirmed  it matches an official register held with this program
  evidenced  the evidence page is open, is on the college's or an official site, and shows the value
  declared   the college states it, but the evidence is missing, closed or does not show it
  conflict   an official register shows something else; the register is used
  rejected   the row breaks a rule of the format; the message says which
Rows whose value is left blank are skipped.
Only the Python standard library is needed. Reading PDF evidence also needs the pdftotext program.
"""
import argparse, csv, datetime, io, ipaddress, os, re, socket, ssl, subprocess, sys, tempfile, time
import urllib.error, urllib.parse as up, urllib.request as ur, urllib.robotparser as rp, html

AGENT = "KeralamDataReader/1.0 (+https://github.com/apjieee-ui/ratings-colleges)"
HEAD = ["field", "item", "period", "value", "evidence_url", "updated_on"]
OFFICIAL = ("gov.in", "nic.in", "nbaind.org", "aicte-india.org", "nirfindia.org", "ktu.edu.in")
MAX_FILE, MAX_EVIDENCE, MAX_LINKS, PAUSE = 2_000_000, 20_000_000, 80, 1.0

# field: (kind, lowest, highest, period, needs an item)
N, T, D, U = "number", "text", "date", "url"
YEAR, AY, NONE = "year", "academic year", "none"
FIELDS = {
 "inst.name": (T, 0, 0, NONE, 0), "inst.keam_code": (T, 0, 0, NONE, 0), "inst.aicte_id": (T, 0, 0, NONE, 0),
 "inst.founded": (N, 1800, 2100, NONE, 0), "inst.autonomous_until": (T, 0, 0, NONE, 0), "inst.ror_id": (T, 0, 0, NONE, 0),
 "course.seats": (N, 0, 1000, AY, 1), "course.admitted": (N, 0, 1200, AY, 1),
 "accreditation.nba": (D, 0, 0, NONE, 1), "accreditation.naac_grade": (T, 0, 0, NONE, 0), "accreditation.naac_until": (D, 0, 0, NONE, 0),
 "result.registered": (N, 0, 5000, YEAR, 1), "result.passed": (N, 0, 5000, YEAR, 1),
 "placement.eligible": (N, 0, 5000, YEAR, 1), "placement.placed": (N, 0, 5000, YEAR, 1),
 "placement.higher_studies": (N, 0, 5000, YEAR, 1), "placement.median_salary_lakh": (N, 0, 200, YEAR, 1),
 "students.total": (N, 0, 100000, AY, 0), "faculty.total": (N, 0, 10000, AY, 0), "faculty.phd": (N, 0, 10000, AY, 0),
 "spending.equipment_lakh": (N, 0, 100000, AY, 0), "research.funding_lakh": (N, 0, 1000000, AY, 0),
 "research.consultancy_lakh": (N, 0, 1000000, AY, 0), "research.phd_awarded": (N, 0, 5000, AY, 0),
 "patent.granted": (T, 0, 0, YEAR, 1), "startup.registered": (T, 0, 0, YEAR, 1), "product.made": (T, 0, 0, YEAR, 1),
 "body.chapter": (N, 0, 20000, YEAR, 1), "award.student": (T, 0, 0, YEAR, 1), "award.faculty": (T, 0, 0, YEAR, 1),
 "award.college": (T, 0, 0, YEAR, 1), "activity.event": (T, 0, 0, YEAR, 1), "facility.main": (T, 0, 0, NONE, 1),
 "alumni.public": (T, 0, 0, NONE, 1), "photo.campus": (U, 0, 0, NONE, 1),
}
PERSONAL = re.compile(r"[\w.+-]+@[\w-]+\.\w+|(?<!\d)(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}(?!\d)|(?<!\d)\d{4}\s\d{4}\s\d{4}(?!\d)")


class Web:
    """Small, careful web client. One per college."""
    def __init__(self, test_host=None):
        self.test, self.robots, self.cache, self.links = test_host, {}, {}, 0

    def allowed_address(self, url):
        p = up.urlparse(url)
        if self.test and p.netloc == self.test:
            return True
        if p.scheme != "https" or not p.hostname or p.username or p.port not in (None, 443):
            return False
        try:
            return all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(p.hostname, 443))
        except (OSError, ValueError):
            return False

    def _open(self, url, limit):
        outer = self

        class Redirect(ur.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, new):
                if not outer.allowed_address(new):
                    raise urllib_error("redirect to an address that is not open https")
                return super().redirect_request(req, fp, code, msg, headers, new)
        op = ur.build_opener(Redirect(), ur.HTTPSHandler(context=ssl.create_default_context()))
        with op.open(ur.Request(url, headers={"User-Agent": AGENT}), timeout=40) as r:
            b = r.read(limit + 1)
            if len(b) > limit:
                raise urllib_error("file is too large")
            return r.geturl(), r.headers.get("Content-Type", ""), b

    def permitted(self, url):
        p = up.urlparse(url)
        root = f"{p.scheme}://{p.netloc}"
        if root not in self.robots:
            rules = rp.RobotFileParser()
            try:
                rules.parse(self._open(root + "/robots.txt", 500_000)[2].decode("utf8", "ignore").splitlines())
            except urllib.error.HTTPError as e:
                rules.parse(["User-agent: *", "Disallow: /"] if e.code in (401, 403) else [])
            except Exception:
                rules.parse([])
            self.robots[root] = rules
        return self.robots[root].can_fetch(AGENT, url)

    def get(self, url, limit):
        if url in self.cache:
            return self.cache[url]
        if not self.allowed_address(url):
            out = (None, "address is not open https", b"", "")
        elif not self.permitted(url):
            out = (None, "robots.txt does not allow it", b"", "")
        else:
            time.sleep(0 if self.test else PAUSE)
            try:
                u, ct, b = self._open(url, limit)
                out = (u, "", b, ct)
            except urllib.error.HTTPError as e:
                out = (None, f"the site answered {e.code}", b"", "")
            except Exception as e:
                out = (None, f"could not be opened: {str(e)[:90]}", b"", "")
        self.cache[url] = out
        return out


def urllib_error(text):
    return urllib.error.URLError(text)


def host(u):
    return (up.urlparse(u).hostname or "").lower().removeprefix("www.")


def find_file(web, site):
    """Returns (address, text, message)."""
    site = site if site.endswith("/") else site + "/"
    first = up.urljoin(site, "/keralam-data.csv")
    u, why, b, ct = web.get(first, MAX_FILE)
    if u and not b.lstrip()[:200].lower().startswith((b"<!doctype", b"<html")):
        return u, b, ""
    h, hw, hb, _ = web.get(site, 5_000_000)
    if not h:
        return None, b"", f"home page: {hw}"
    for m in re.finditer(r'href\s*=\s*["\']?([^"\'\s>]+keralam-data\.csv)', hb.decode("utf8", "ignore"), re.I):
        v = up.urljoin(h, html.unescape(m[1]))
        if host(v) != host(site) and not host(v).endswith("." + host(site)):
            continue
        u, why, b, ct = web.get(v, MAX_FILE)
        if u:
            return u, b, ""
    return None, b"", "no keralam-data.csv at the site root or linked from the home page"


def to_date(s):
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def check_row(r):
    """Returns an error message, or an empty string."""
    f = r["field"]
    if f not in FIELDS:
        return "unknown field name"
    kind, lo, hi, per, item = FIELDS[f]
    v = r["value"]
    if item and not r["item"]:
        return "this field needs an item"
    if kind == N:
        try:
            x = float(v)
        except ValueError:
            return "value must be a plain number, with no commas or units"
        if not lo <= x <= hi:
            return f"value must be between {lo} and {hi}"
    if kind == D and not to_date(v):
        return "value must be a date written as 2027-06-30"
    if kind == U and not v.startswith("https://"):
        return "value must be an https address"
    if per == YEAR and not re.fullmatch(r"20\d\d", r["period"]):
        return "period must be a year, such as 2026"
    if per == AY and not (re.fullmatch(r"20\d\d-\d\d", r["period"]) and int(r["period"][5:]) == (int(r["period"][2:4]) + 1) % 100):
        return "period must be an academic year, such as 2026-27"
    d = to_date(r["updated_on"])
    if not d or d > datetime.date.today():
        return "updated_on must be a past date written as 2027-03-31"
    if not f.startswith("inst.") and PERSONAL.search(" ".join((r["item"], v))):
        return "remove the e-mail address, phone number or ID number"
    return ""


def norm(s):
    s = re.sub(r"\(.*?\)", lambda m: " " + m[0][1:-1] + " ", s.lower()).replace("&", " and ")
    s = re.sub(r"\b(b\.?\s?tech|m\.?\s?tech|in|and|engineering|engg|technology)\b|[^a-z0-9 ]", " ", s)
    return " ".join(s.split())


def level(s):
    m = re.match(r"\s*(b|m)\.?\s?tech", s, re.I)
    return {"b": "B.Tech", "m": "M.Tech"}.get(m[1].lower(), "") if m else ""


def load_registers(folder):
    reg = {"seats": {}, "nba": {}, "naac": {}}
    def rows(n):
        p = os.path.join(folder, n)
        return csv.DictReader(open(p, encoding="utf-8-sig")) if os.path.exists(p) else []
    for r in rows("aicte-seats.csv"):
        reg["seats"][r["code"], r["level"], norm(r["course"]), r["period"]] = float(r["seats"])
    for r in rows("nba.csv"):
        reg["nba"][r["code"], r["level"], norm(r["programme"])] = r["valid_until"]
    for r in rows("naac.csv"):
        reg["naac"][r["code"]] = r["grade"]
    return reg


def against_register(code, r, reg):
    if r["field"] == "course.seats":
        v = reg["seats"].get((code, level(r["item"]), norm(r["item"]), r["period"]))
        if v is not None:
            return ("confirmed", "matches the AICTE record") if v == float(r["value"]) else ("conflict", f"AICTE shows {v:g} seats")
    if r["field"] == "accreditation.nba":
        v = reg["nba"].get((code, level(r["item"]), norm(r["item"])))
        if v:
            return ("confirmed", "matches the NBA register") if v == r["value"][:7] else ("conflict", f"the NBA register shows {v}")
    if r["field"] == "accreditation.naac_grade":
        v = reg["naac"].get(code)
        if v:
            return ("confirmed", "matches the NAAC list") if v == r["value"].strip() else ("conflict", f"the NAAC list shows {v}")
    return None


def page_text(b, ct, url):
    if b[:5] == b"%PDF-":
        try:
            with tempfile.NamedTemporaryFile(suffix=".pdf") as t:
                t.write(b); t.flush()
                return subprocess.run(["pdftotext", "-layout", t.name, "-"], capture_output=True, timeout=60).stdout.decode("utf8", "ignore")
        except (OSError, subprocess.SubprocessError):
            return ""
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", b.decode("utf8", "ignore"))
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def shows(text, r):
    t = " ".join(text.split()).lower()
    if not t:
        return False
    v = r["value"]
    kind = FIELDS[r["field"]][0]
    if kind == N:
        x = float(v)
        forms = {v.lower(), f"{x:g}", f"{x:,.0f}" if x == int(x) else f"{x:,}"}
        if x == int(x) and x >= 1000:       # Indian grouping, 1,23,456
            s = str(int(x)); a, z = s[:-3], s[-3:]
            forms.add(re.sub(r"(?<=\d)(?=(\d\d)+$)", ",", a) + "," + z)
        ok = any(re.search(r"(?<![\d.,])" + re.escape(q) + r"(?![\d]|[.,]\d)", t) for q in forms)
    elif kind == D:
        d = to_date(v)
        ok = any(q in t for q in (v, d.strftime("%d-%m-%Y"), d.strftime("%d/%m/%Y"), d.strftime("%d.%m.%Y"), d.strftime("%-d %B %Y").lower(), d.strftime("%B %Y").lower()))
    else:
        ok = " ".join(v.lower().split()) in t
    if ok and r["item"] and r["field"].split(".")[0] in ("patent", "startup", "body", "award", "product"):
        ok = " ".join(r["item"].lower().split()) in t
    return ok


PAIRS = [("result.passed", "result.registered"), ("placement.placed", "placement.eligible"), ("faculty.phd", "faculty.total")]


def check_college(code, site, web, raw, reg, file_url=""):
    out = []
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return [], "the file is not saved as UTF-8"
    rd = csv.DictReader(io.StringIO(text))
    if [c.strip().lower() for c in (rd.fieldnames or [])] != HEAD:
        return [], "the first line must be: " + ",".join(HEAD)
    rows = [{k.strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in rd]
    rows = [r for r in rows if r.get("value")]          # rows left blank are skipped
    if len(rows) > 5000:
        return [], "the file has more than 5,000 rows"
    own = {r["value"].upper() for r in rows if r["field"] == "inst.keam_code"}
    if code and own and own != {code.upper()}:
        return [], f"the file is for {', '.join(sorted(own))}, not {code}"
    seen, val = set(), {}
    for r in rows:
        why = check_row(r)
        key = (r["field"], r["item"].lower(), r["period"])
        if not why and key in seen:
            why = "the same field, item and period appears twice"
        seen.add(key)
        if not why and FIELDS[r["field"]][0] == N:
            val[key] = float(r["value"])
        out.append({**r, "result": "rejected" if why else "", "note": why})
    for r in out:
        for small, big in PAIRS:
            if r["field"] == small and not r["result"]:
                b = val.get((big, r["item"].lower(), r["period"]))
                if b is not None and float(r["value"]) > b:
                    r["result"], r["note"] = "rejected", f"larger than {big} ({b:g})"
    for r in out:
        if r["result"]:
            continue
        z = against_register(code, r, reg)
        if z:
            r["result"], r["note"] = z
            continue
        u = r["evidence_url"]
        if not u:
            r["result"], r["note"] = "declared", "no evidence address given"
            continue
        h = host(u)
        if not (site and (h == host(site) or h.endswith("." + host(site)))) and not any(h == q or h.endswith("." + q) for q in OFFICIAL):
            r["result"], r["note"] = "declared", "the evidence is not on the college's site or an official site"
            continue
        if web is None:
            r["result"], r["note"] = "declared", "evidence not opened in this check"
            continue
        if u not in web.cache:
            web.links += 1
            if web.links > MAX_LINKS:
                r["result"], r["note"] = "declared", f"more than {MAX_LINKS} evidence pages; not opened this time"
                continue
        got, why, b, ct = web.get(u, MAX_EVIDENCE)
        if not got:
            r["result"], r["note"] = "declared", "evidence: " + why
        elif FIELDS[r["field"]][0] == U or shows(page_text(b, ct, u), r):
            r["result"], r["note"] = "evidenced", "found on the evidence page"
        else:
            r["result"], r["note"] = "declared", "the evidence page opens but does not show this value as text"
    return out, ""


def main():
    a = argparse.ArgumentParser(description="Read and check the open data files of colleges")
    a.add_argument("--sites"); a.add_argument("--file"); a.add_argument("--code", default=""); a.add_argument("--site", default="")
    a.add_argument("--registers", default="registers"); a.add_argument("--out", default="results.csv")
    a.add_argument("--open-evidence", action="store_true", help="with --file: also open the evidence pages")
    a.add_argument("--test-host", help=argparse.SUPPRESS)
    o = a.parse_args()
    reg, res, summary = load_registers(o.registers), [], []
    if o.file:
        web = Web(o.test_host) if o.open_evidence else None
        rows, why = check_college(o.code, o.site, web, open(o.file, "rb").read(), reg)
        jobs = [(o.code or "-", o.file, rows, why)]
    elif o.sites:
        jobs = []
        for s in csv.DictReader(open(o.sites, encoding="utf-8-sig")):
            if not s["website"]:
                jobs.append((s["code"], "", [], "no website on record")); continue
            web = Web(o.test_host)
            u, raw, why = find_file(web, s["website"])
            rows = []
            if u:
                rows, why = check_college(s["code"], s["website"], web, raw, reg, u)
            jobs.append((s["code"], u or "", rows, why))
            print(f"{s['code']}: {why or str(len(rows)) + ' rows read'}", flush=True)
    else:
        a.error("give --sites or --file")
    with open(o.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["code"] + HEAD + ["result", "note", "file", "read_on"])
        for code, u, rows, why in jobs:
            for r in rows:
                w.writerow([code] + [r[c] for c in HEAD] + [r["result"], r["note"], u, datetime.date.today()])
            if not rows:
                w.writerow([code] + [""] * 6 + ["no file", why, u, datetime.date.today()])
    count = {}
    for _, _, rows, _ in jobs:
        for r in rows:
            count[r["result"]] = count.get(r["result"], 0) + 1
            if o.file and r["result"] in ("rejected", "conflict"):
                print(f"{r['result']}: {r['field']} | {r['item']} | {r['period']} | {r['note']}")
    if o.file and jobs[0][3]:
        print("The file could not be read:", jobs[0][3])
    print("Totals:", ", ".join(f"{k} {v}" for k, v in sorted(count.items())) or "nothing read")


if __name__ == "__main__":
    main()
