# Engineering Colleges and Universities of Keralam 2026

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking or rating. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ratings to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](../DISCLAIMER.md).

One page for each of 164 institutions: what it teaches, what it does best, what sets it apart, its approvals, and its ratings in ten areas. Figures are as of 27 December 2026.

- **Report:** [PDF, 196 pages](../reports/keralam-colleges-2026.pdf)
- **Database:** [Excel workbook](Keralam%20Engineering%20Colleges%20Database%202026.xlsx), or the CSV files below
- **Research quality you can check:** [every paper, the script and the ratings](research-quality/README.md)
- **For colleges:** [how to supply your own data](open-data/README.md)

## Ratings, not ranks

Each area is rated from 1 to 5. The overall rating is their weighted average. No college is placed first or last.

| Area | Weight | Based on |
| --- | --- | --- |
| Exam results | 14% | KTU pass rates of three batches, adjusted for the year |
| Accreditation | 12% | 70% valid NBA courses, 30% NAAC grade |
| Student intake | 10% | KEAM closing ranks, average of recent years |
| Teachers | 12% | Teachers with a Ph.D., their background, and active authors |
| Research quality | 18% | Citation impact, share of papers in the world’s top tenth, and share in core journals. [Fully checkable](research-quality/README.md) |
| Innovation | 10% | Patents, start-ups, incubators, IDEA labs, chip projects and research income |
| Placements | 12% | Share placed and median salary |
| Facilities | 4% | Yearly spending on equipment for each student |
| Alumni | 4% | Researchers abroad and alumni with public profiles |
| Clubs and awards | 4% | Professional body chapters, awards and official listings |

- The steps between ratings are fixed, so one college can rise without another falling. They are in [02-ratings-by-area](csv/02-ratings-by-area.csv) and [03-rating-method](csv/03-rating-method.csv).
- An area without data is not rated and does not count against the college.
- The overall rating is firm when the rated areas carry 60% of the weight or more (58 institutions), and provisional between 36% and 60% (69 institutions). The other 37 have no overall rating.
- Every overall rating has a range beside it, which shows how much it depends on the weights. Each weight is moved at random between half and double its value, 5,000 times, and the range holds the middle 90% of the results. College of Engineering Trivandrum, for example, is rated 4.3, with a range of 4.1 to 4.5. The range does not cover missing or wrong data. If two ranges overlap, a small gap between the ratings may mean little.
- Each retracted paper removes 100 papers from the count used for research quality. Up to 0.75 is also taken off the overall rating, weighted by the published reason. This double effect is a deliberate choice. [What counting once would do](../academic-quality-framework-2026/csv/43-retraction-rule-test.csv). A retraction does not prove wrongdoing.

**Worked example.** A college rated 4 for exam results (weight 14), 3 for accreditation (12), 4 for intake (10) and 2 for clubs and awards (4) has rated areas worth 40%. Its overall rating is (4×14 + 3×12 + 4×10 + 2×4) ÷ 40 = 3.5, marked provisional.

**Check it yourself.** [rating_range.py](rating_range.py) works out every overall rating and range again from the CSV files. It needs only Python 3.

## Files

| File | What it holds | Rows |
| --- | --- | --- |
| [01-institutions.csv](csv/01-institutions.csv) | One row for each institution: what it offers best, ratings with their range, seats, closing ranks, approvals, papers | 164 |
| [02-ratings-by-area.csv](csv/02-ratings-by-area.csv) | Rating, score and key figure for each of the ten areas, the overall rating and its range | 164 |
| [03-rating-method.csv](csv/03-rating-method.csv) | Weight and fixed steps for each area | 10 |
| [04-research-quality.csv](csv/04-research-quality.csv) | Research rating and its three measures for each institution | 164 |
| [05-retracted-papers.csv](csv/05-retracted-papers.csv) | Every retracted paper counted, with the notice where one is registered | 132 |
| [06-courses-by-year.csv](csv/06-courses-by-year.csv) | B.Tech seats and closing ranks by year | 949 |
| [07-m-tech-and-m-sc.csv](csv/07-m-tech-and-m-sc.csv) | Postgraduate courses | 422 |
| [08-aicte-approvals.csv](csv/08-aicte-approvals.csv) | Approved seats for every B.Tech and M.Tech course, 2021-22 to 2026-27 | 1,507 |
| [09-nba-accreditations.csv](csv/09-nba-accreditations.csv) | Every entry valid on 27 December 2026 | 280 |
| [10-facts-and-sources.csv](csv/10-facts-and-sources.csv) | Achievements, student life and facilities, with the page each was read from | 660 |
| [11-alumni.csv](csv/11-alumni.csv) | Public figures with published profiles | 36 |
| [12-data-file-for-colleges.csv](csv/12-data-file-for-colleges.csv) | The fields a college can publish | 35 |
| [13-missing-data.csv](csv/13-missing-data.csv) | What could not be found for each institution | 164 |

## Limits

- Achievements, student life and facilities are what colleges say about themselves. No third party checked them.
- The 2024 seat list could not be opened. The NAAC list is dated 14 August 2025, so newer grades may be missing.
- 32 official websites could not be read this quarter.
- The scores behind nine of the ten areas come from the [Academic Quality Ranking Framework 2026](../academic-quality-framework-2026/README.md), version 1, corrected for the NBA register of 27 December 2026. Version 2 of that study uses the ratings of this directory for its colleges.
- NIT Calicut, IIT Palakkad and IIST are scored on a stricter India-wide scale, except for research and accreditation.

## Sources

KEAM prospectuses and last-rank tables; JoSAA; KTU results; the AICTE dashboard; the NBA register; NAAC and UGC lists; NIRF filings; OpenAlex; Retraction Watch; official websites; Wikipedia and Wikidata. Source data stays under the terms of its publisher. The photographs in the PDF are from Wikimedia Commons, credited on its page 195.
