# Research quality, checkable paper by paper

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking or rating. Do not use it for formal rankings, admission or counselling decisions, hiring, promotion, funding, accreditation or any other official purpose. It rates institutions, not people. A retraction does not prove wrongdoing. [Read the full disclaimer](../../DISCLAIMER.md).

90 institutions in Keralam are rated from 1 to 5, 65 of them firmly. Every one of the papers behind the ratings is listed in [papers](papers), with its DOI. Read on 2026-12-27.

## What is measured

| Measure | What it shows | Weight | World |
| --- | --- | --- | --- |
| Citation impact | Citations against papers of the same field, year and type. One paper counts for 20 at most | 40% | 1.00 |
| Papers in the top tenth | Share among the most cited tenth in the world for their field and year | 35% | 10.9% |
| Core journals and proceedings | Share in outlets on the core list kept by Leiden University | 25% | 49.1% |

Each measure is divided by the world figure and combined. An index of 1.00 is the world average. The number of papers does not raise the rating.

| Rating | Index | Meaning |
| --- | --- | --- |
| 5 | 2.11 or more | Level of established universities abroad (median of ten) |
| 4 | 1.2 | Above world average |
| 3 | 0.8 | About world average |
| 2 | 0.4 | Below world average |
| 1 | under 0.4 | Well below, or reduced by the retraction rule |

## Rules

- Papers of 2021 to 2025: articles, reviews, conference papers and book chapters.
- A paper counts only if it has a DOI and an address printed on it names the institution. The address is in the column `affiliation_as_printed`.
- 50 papers or more give a firm rating, 20 to 49 a provisional one, and fewer give none.
- **Retraction rule:** each retracted paper removes 100 papers, and the index is cut by the same share. The rule is severe for small colleges: one retraction can take a rating to 1. `rating_before_retractions` shows the rating without it.
- `likely_low` and `likely_high` show how far the rating could move by chance alone.

**Worked example, College of Engineering Trivandrum.** 0.40 × 1.02 + 0.35 × (9.7% ÷ 10.9%) + 0.25 × (54.0% ÷ 49.1%) = 1.00. Its 3 retracted papers remove 300 of 1,510, which leaves 80.1%. The index is 0.80, a rating of 3.

## Check it yourself

You need Python 3.9 or later, and nothing else.

```
python3 research_rating.py rate                              # repeat every rating from the files, with no internet
python3 research_rating.py verify --code TVE --sample 50     # compare 50 papers with OpenAlex and Crossref today
python3 research_rating.py fetch                             # read every paper afresh
python3 research_rating.py benchmark                         # read the universities abroad and world figures afresh
```

By hand: open `papers/<code>.csv`, take any DOI, and open `https://doi.org/<DOI>`. The same paper is at `https://openalex.org/<openalex_id>`.

## Checks already made

- 1,350 papers, up to 15 from each rated institution, were compared with Crossref, the publishers' own register. The title matched for all 1,290 papers it holds. The other 60 DOIs are registered elsewhere.
- All 124 retracted papers are marked as retracted or withdrawn in the publisher's Crossref record. They are in [retracted-papers.csv](retracted-papers.csv).

## Limits

- Citation impact, the top tenth and the core list are worked out by OpenAlex. You can read them there, but Crossref does not hold them.
- Citations grow every day, so a fresh reading will differ a little from these files.
- A paper whose address leaves out the college's name, or that has no DOI, is not counted.
- For the affiliating universities, papers by affiliated colleges that name the university are counted too. APJ Abdul Kalam Technological University is not rated for this reason.
- Citations are an imperfect sign of quality. They say little about teaching, products or service to society.

## Files

| File | What it holds |
| --- | --- |
| [research-ratings.csv](research-ratings.csv) | The ratings and every step of the calculation |
| [papers](papers) | One file for each institution, 44,407 rows in all |
| [retracted-papers.csv](retracted-papers.csv) | Retracted papers, with the notice where one is registered |
| [benchmark.json](benchmark.json) | World figures and the 20 universities abroad |
| [institutions.json](institutions.json) | How each institution is found: its OpenAlex number, or the words searched for |
| [research_rating.py](research_rating.py) | The program |
