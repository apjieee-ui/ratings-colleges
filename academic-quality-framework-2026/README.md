# Academic Quality Ranking Framework 2026 (Keralam Focus)

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ranking tables to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](../DISCLAIMER.md).

This study rates engineering colleges, research institutions, subjects, innovation and postgraduate programmes. It is an independent data-driven ranking. It is not an official one, and its weights are a judgement.

[Read the illustrated report (68 pages)](../reports/academic-quality-ranking-framework-2026.pdf) or open the [Excel workbook](Academic%20Quality%20Ranking%20Framework%202026%20%28Keralam%20Focus%29.xlsx).

## Version 2.1, 1 January 2027

- **Districts compared.** Pages 14 to 17 of the report compare the 14 districts on four separate measures: B.Tech places, graduates, pass rate, and the share of students in colleges rated 3 or more. There is no combined district score.
- **Main finding.** For every 1,000 young people of one age, KTU colleges in Ernakulam produce 88 B.Tech graduates and those in Malappuram 5. The average for Keralam is 33. Most of the gap is in places, not in pass rates.
- **Read with care.** The figures show where colleges are, not where students come from. They leave out NIT Calicut, which would lift Kozhikode from 11 to 34. The report lists the other limits.
- **Figures.** [44-districts.csv](csv/44-districts.csv) has them all. This table is not in the Excel workbook.
- No college rating or national rank has changed.

## Version 2, 28 December 2026

- **Ratings, not ranks.** The 130 Keralam colleges have ratings from 1 to 5 in ten areas and one overall rating with a range. They are listed from A to Z. These are the same ratings as in the [Keralam directory](../keralam-colleges-2026/README.md).
- **Missing data no longer counts against a college.** An area without data is not rated.
- **NBA counts corrected.** The full register was read again. Counts changed for 18 of the 130 colleges, 52 courses and 47 of the 490 institutions in the India list.
- **Retraction rule unchanged.** Each retracted paper still removes 100 papers from the count, and up to 0.75 is taken off the overall rating.
- **Counts beside rates.** [42-counts-behind-the-rates.csv](csv/42-counts-behind-the-rates.csv) gives the numbers behind each rate.
- **Still ranked:** the India list, courses, subjects, research, innovation and master's programmes.
- [Version 1](version-1/README.md) is kept for reference.

## How a college rating is built

1. **Collect evidence.** Papers, exam results, entrance ranks, accreditation, placements, patents and awards, mostly for 2021 to 2025. A figure that cannot be found is left blank.
2. **Apply the retraction rule.** Each retracted paper removes 100 papers from the count, and their citations with them.
3. **Score each area** against a fixed yardstick.
4. **Rate each area from 1 to 5** with the fixed steps below. An area without data is not rated.
5. **Combine.** The overall rating is the weighted average of the rated areas, less up to 0.75 for retracted papers.

| Area | Weight | Based on | Score needed for 2, 3, 4 and 5 |
| --- | --- | --- | --- |
| Exam results | 14% | KTU pass rates of three batches, adjusted for the year | 33, 44, 60, 77 |
| Accreditation | 12% | 70% valid NBA courses, 30% NAAC grade | 20, 40, 60, 80 |
| Student intake | 10% | KEAM closing ranks, average of recent years | 7, 14, 42, 75 |
| Teachers | 12% | Teachers with a Ph.D., their background, and active authors | 25, 47, 63, 71 |
| Research quality | 18% | Citation impact, share of papers in the world’s top tenth, and share in core journals. [Every paper can be checked](../keralam-colleges-2026/research-quality/README.md) | 0.4, 0.8, 1.2, 2.11 |
| Innovation | 10% | Patents, start-ups, incubators, IDEA labs, chip projects and research income | 5, 10, 20, 41 |
| Placements | 12% | Share placed and median salary | 43, 52, 61, 73 |
| Facilities | 4% | Yearly spending on equipment for each student | 8, 22, 33, 42 |
| Alumni | 4% | Researchers abroad and alumni with public profiles | 12, 18, 29, 40 |
| Clubs and awards | 4% | Professional body chapters, awards and official listings | 5, 9, 23, 55 |

- Nine areas have a score out of 100. Research quality is an index where the world average is 1.
- A rating is **firm** when the rated areas carry 60% of the weight or more (55 of the 130 colleges), and **provisional** between 36% and 60% (69). Six have no overall rating.
- The **range** shows how much the rating depends on the weights. Each weight is moved at random between half and double its value, 5,000 times, and the range holds the middle 90% of the results. It does not cover missing or wrong data. If two ranges overlap, a small gap between the ratings may mean little.
- Inside an area, a missing part can still get a low default. The [method table](csv/20-method.csv) lists these.

**[See the standing of every Keralam college](KERALAM-COLLEGES.md)**, from A to Z.

The **India list** still ranks 490 institutions on a score out of 100, from eleven measures. Its [method table](csv/05-india-rating-method.csv) gives the weights and explains how entrance ranks from different states are compared. Bands: A from 55, B from 42, C from 30, D from 20, E below 20. A missing figure still gets a low default there.

## Worked example: College of Engineering Trivandrum (CET)

| Area | Score | Rating | Weight | Points |
| --- | --- | --- | --- | --- |
| Exam results | 88.9 | 5 | 14% | 0.70 |
| Accreditation | 56 | 3 | 12% | 0.36 |
| Student intake | 94.3 | 5 | 10% | 0.50 |
| Teachers | 72.3 | 5 | 12% | 0.60 |
| Research quality | 0.8 | 3 | 18% | 0.54 |
| Innovation | 59.1 | 5 | 10% | 0.50 |
| Placements | 84.6 | 5 | 12% | 0.60 |
| Facilities | 38.9 | 4 | 4% | 0.16 |
| Alumni | 90.8 | 5 | 4% | 0.20 |
| Clubs and awards | 76.3 | 5 | 4% | 0.20 |
| Weighted average | | | 100% | 4.36 |
| Deduction for 3 retracted papers | | | | −0.06 |
| **Overall rating** | | | | **4.3**, range 4.1 to 4.5 |

The evidence behind each line is on page 30 of the report, and the raw figures are in the [Evidence table](csv/19-evidence.csv).

## Merging two colleges

Scores and ratings cannot be added or averaged. Add the counts, then work out each rate, area rating and the overall rating again. Example with two separate colleges:

| | TKM College of Engineering | TKM Institute of Technology | Merged |
| --- | --- | --- | --- |
| Overall rating | 4.3 | 1.9 | Not 3.1, and not 6.2 |
| Students passed | 1,852 of 2,419 = 77% | 366 of 682 = 54% | 2,218 of 3,101 = 72% |
| Teachers with a Ph.D. | 111 of 257 = 43% | 19 of 72 = 26% | 130 of 329 = 40% |
| Papers 2021-25 | 845 | 83 | 928 |
| Retracted papers | 1 | 9 | 10 |
| Papers kept under the rule | 745 | 0 | 0, because 10 × 100 is more than 928 |

The "Merge two colleges" tab in the workbook does this for any two.

## What a weighted total hides

Every index that adds weighted marks has these limits. NIRF and other national rankings share them.

- **Strength can hide weakness.** Read the ten areas before the overall rating.
- **The weights are a judgement.** The range shows by how much other weights would change the result.
- **Size disappears.** A rate of 80% can stand for 40 students or 800, so the counts are published too.

## The other ratings and rankings

| Ranking | What decides the order |
| --- | --- |
| [ERI ratings](csv/02-eri-ratings.csv) | Excellence in Research for India, a 1 to 5 scale. 5 matches a leading university abroad, and 3 is at least 80% of the international average. ERI is the name of this scheme, not a government rating |
| [National research ranking](csv/29-national-research-ranking.csv) | 65% research quality and impact, 35% number of papers in the world top 10% |
| [Keralam](csv/27-kerala-research-ranking.csv) and [India](csv/28-india-research-ranking.csv) research rankings | 60% research quality, 40% impact. Size counts for little |
| [Subject rankings](csv/23-india-by-branch.csv) | 60% research quality, 40% impact, inside each computing or engineering area |
| [Keralam innovation ranking](csv/30-kerala-innovation-ranking.csv) | Products and technology transfer 35%, patents 25%, start-ups 20%, national ratings 20% |
| [India innovation ranking](csv/31-india-innovation-ranking.csv) | National patent score 45%, national rankings 20%, income per teacher 20%, innovation council stars 15% |
| [MTech and MSc ranking](csv/35-mtech-and-msc-ranking.csv) | Placement or further study 25%, salary 20%, completion 10%, research quality 30%, PhD students 5%, faculty background 10% |
| [Top courses](csv/11-top-courses.csv) | Entry rank 50%, accreditation 25%, overall rating of the college 25% |

## Limits

- **Many figures are missing.** An area without data is not rated, and 69 colleges have only a provisional rating. The India list still gives a low default, so a low score there can mean that little was published.
- **The India list may leave some out.** At least ten institutions outside Keralam that now hold a valid Tier I accreditation are not among the 490.
- **Retractions count twice for a college,** in research quality and as a deduction. This is a deliberate choice, reviewed and kept on 28 December 2026. [43-retraction-rule-test.csv](csv/43-retraction-rule-test.csv) shows what counting them once, by share of papers, would do.
- **The retraction rule is severe for small colleges.** One retraction can remove more papers than a college published. Retractions do not prove wrongdoing.
- **Mahatma Gandhi University is placed too high in the India innovation ranking.** The table uses income the university declared, and its annual accounts show far less.
- **The University of Rajasthan and the Central University of Rajasthan may be ranked wrongly** in the National research ranking, because OpenAlex mixes their papers.
- **Placement, salary, patent and income figures** are often declared by the colleges themselves.

In the tables, "My setting" marks a value the authors chose. "Your rule" marks the retraction rule set for this study.

## Files

| File | What it holds | Rows |
| --- | --- | --- |
| [00-disclaimer.csv](csv/00-disclaimer.csv) | What this analysis must not be used for | 6 |
| [01-college-ratings.csv](csv/01-college-ratings.csv) | 130 engineering colleges in Keralam: ten area ratings, overall rating and range | 130 |
| [02-eri-ratings.csv](csv/02-eri-ratings.csv) | The same colleges rated 1 to 5 against international benchmarks | 130 |
| [03-india-engineering-ratings.csv](csv/03-india-engineering-ratings.csv) | 490 engineering institutions across India | 490 |
| [04-india-by-state.csv](csv/04-india-by-state.csv) | Summary of the India ratings for each state | 32 |
| [05-india-rating-method.csv](csv/05-india-rating-method.csv) | Weights, settings, entrance-rank conversion and sources for the India ratings | 79 |
| [06-kerala-in-india.csv](csv/06-kerala-in-india.csv) | Where Keralam institutions stand in India | 68 |
| [07-india-comparison.csv](csv/07-india-comparison.csv) | Keralam institutions beside private universities | 116 |
| [08-eri-benchmarks.csv](csv/08-eri-benchmarks.csv) | The benchmark behind each 1 to 5 rating, with its source | 75 |
| [09-eri-research-fields.csv](csv/09-eri-research-fields.csv) | Research ratings by field | 171 |
| [10-international-panel.csv](csv/10-international-panel.csv) | Universities abroad used as research benchmarks | 1,027 |
| [11-top-courses.csv](csv/11-top-courses.csv) | BTech courses in Keralam, ranked | 792 |
| [12-branch-leaders.csv](csv/12-branch-leaders.csv) | Leading colleges for each branch | 35 |
| [13-national-and-university.csv](csv/13-national-and-university.csv) | National and university institutes in Keralam | 12 |
| [14-alumni.csv](csv/14-alumni.csv) | Publicly known alumni of Keralam colleges | 74 |
| [15-visible-alumni.csv](csv/15-visible-alumni.csv) | Alumni with Wikipedia articles in two or more languages | 80 |
| [16-innovation-evidence.csv](csv/16-innovation-evidence.csv) | Patents, start-ups, incubators and income by college | 43 |
| [17-bodies-and-awards.csv](csv/17-bodies-and-awards.csv) | Professional body chapters and awards, with the page read | 329 |
| [18-international-benchmark.csv](csv/18-international-benchmark.csv) | Keralam evidence beside international yardsticks | 10 |
| [19-evidence.csv](csv/19-evidence.csv) | The raw figures behind the college ratings | 130 |
| [20-method.csv](csv/20-method.csv) | Weights, settings, limits and sources | 189 |
| [21-kerala-branch-matrix.csv](csv/21-kerala-branch-matrix.csv) | Keralam institutions by research area | 44 |
| [22-kerala-by-branch.csv](csv/22-kerala-by-branch.csv) | Keralam ranks in each research area | 245 |
| [23-india-by-branch.csv](csv/23-india-by-branch.csv) | India ranks in each research area | 5,614 |
| [24-top-100-by-subject.csv](csv/24-top-100-by-subject.csv) | First 100 institutions in each subject | 102 |
| [25-top-100-institutions-ranks.csv](csv/25-top-100-institutions-ranks.csv) | Subject ranks of the overall top 100 | 102 |
| [26-branch-ranking-method.csv](csv/26-branch-ranking-method.csv) | Weights and settings for the subject rankings | 56 |
| [27-kerala-research-ranking.csv](csv/27-kerala-research-ranking.csv) | Research institutions in Keralam | 28 |
| [28-india-research-ranking.csv](csv/28-india-research-ranking.csv) | Research institutions in India, by quality of the average paper | 186 |
| [29-national-research-ranking.csv](csv/29-national-research-ranking.csv) | 1,006 institutions, by quality and volume of strong papers | 1,006 |
| [30-kerala-innovation-ranking.csv](csv/30-kerala-innovation-ranking.csv) | Products, patents, start-ups and national ratings in Keralam | 28 |
| [31-india-innovation-ranking.csv](csv/31-india-innovation-ranking.csv) | Patents, national rankings and income across India | 135 |
| [32-patents-by-institution.csv](csv/32-patents-by-institution.csv) | Indian patents granted, with patent numbers | 30 |
| [33-chips-made.csv](csv/33-chips-made.csv) | Chips designed or made, with sources | 90 |
| [34-iic-star-ratings.csv](csv/34-iic-star-ratings.csv) | Innovation council star ratings over three years | 216 |
| [35-mtech-and-msc-ranking.csv](csv/35-mtech-and-msc-ranking.csv) | Postgraduate programmes, ranked | 121 |
| [36-mtech-and-msc-programmes.csv](csv/36-mtech-and-msc-programmes.csv) | Programmes and seats | 120 |
| [37-research-ranking-method.csv](csv/37-research-ranking-method.csv) | Weights and settings for the research, innovation and postgraduate rankings | 81 |
| [38-keralam-college-standings.csv](csv/38-keralam-college-standings.csv) | Every Keralam college: overall rating, range, district and rank in India, plus those not covered | 150 |
| [39-what-changed-in-version-2.csv](csv/39-what-changed-in-version-2.csv) | What changed since version 1 | 10 |
| [40-college-area-scores.csv](csv/40-college-area-scores.csv) | Score and key figure for each area and college | 130 |
| [41-college-rating-method.csv](csv/41-college-rating-method.csv) | Weights, steps and rules of the college ratings | 14 |
| [42-counts-behind-the-rates.csv](csv/42-counts-behind-the-rates.csv) | Counts behind each rate, for checking or merging | 130 |
| [43-retraction-rule-test.csv](csv/43-retraction-rule-test.csv) | Overall ratings if each retraction counted once | 37 |
| [44-districts.csv](csv/44-districts.csv) | The 14 districts and the state total: places, graduates, pass rate and population | 15 |
