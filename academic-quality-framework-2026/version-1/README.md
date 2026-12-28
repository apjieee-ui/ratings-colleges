# Academic Quality Ranking Framework 2026 (Keralam Focus)

> [!IMPORTANT]
> **This is version 1, of 24 December 2026, kept for reference.** [Version 2](../README.md) replaced it on 28 December 2026. Its college scores and ranks are out of date: NBA counts were too low for some colleges, and missing figures counted against them.

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ranking tables to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](../../DISCLAIMER.md).

This study rates engineering colleges, research institutions, subjects, innovation and postgraduate programmes. It is an independent data-driven ranking. It is not an official one, and its weights are a judgement.

[Read the illustrated report (63 pages)](academic-quality-ranking-framework-2026.pdf) or open the [Excel workbook](Academic%20Quality%20Ranking%20Framework%202026%20%28Keralam%20Focus%29.xlsx), where changing a weight updates the scores that depend on it.

## How a college score is built

1. **Collect evidence.** Papers, exam results, entrance ranks, accreditation, placements, patents and awards are gathered for each college, mostly for 2021 to 2025.
2. **Apply the retraction rule.** Each retracted paper removes 100 papers from the count, and their citations with them.
3. **Mark each measure from 0 to 100** against a full-marks level. For research, that level comes from leading universities abroad.
4. **Weight the eleven marks and add them.**
5. **Take off a misconduct penalty** of up to 15 points, based on the rate of retractions and the reasons published for them.

| Measure | Weight | How a Keralam college is scored |
| --- | --- | --- |
| Teaching quality | 14% | 55% KTU pass rate over 2022, 2024 and 2025, adjusted for the year. 45% valid NBA accreditation. |
| Research quality | 13% | 55% citation impact of 2021-25 papers after the retraction cut, against leading universities abroad. 25% society index: papers on UN goals, written with companies or free to read. 20% number of papers. |
| Student quality | 10% | KEAM general-merit closing ranks, average of 2022, 2024, 2025 and 2026, scaled to the same list size. Half from the median of all courses, half from computer science. No closing rank scores zero. |
| Faculty quality | 14% | 40% share of faculty with a PhD. 40% share of active researchers who have worked or studied at one of 82 top universities. 20% authors with 3 or more papers in 2021-25 per 100 final-year students. |
| Publication quality | 10% | 50% share of 2021-25 papers in the world top 10% by citations. 25% share in the top 1%. 25% share in core journals and proceedings, a list kept by Leiden University that leaves out weak and local outlets. All after the retraction cut. |
| Innovation | 10% | Granted patents 20, startups 20, funded incubator 20 (upgraded innovation centre 10), sponsored research and consultancy 10, AICTE IDEA Lab 10, national chip design project 10, startups with outside funding 5, Startup Mission accreditation 5. |
| Facilities | 7% | Spending a year per student on library, laboratories, workshops and other equipment, buildings left out. Average of the three years in the college filing. |
| Alumni | 7% | 50% people who were at the college in 2006 or later and are now researchers at one of 62 top universities abroad. 25% alumni in technical, business or academic work with a Wikipedia article. 25% people on the alumni page of the college who work abroad or hold a global role. |
| Placements | 10% | Half share of graduates placed, half median salary. Averages of the last three graduating batches where the college filed them, otherwise the one batch found. |
| Professional bodies | 2% | Number of different professional bodies with a chapter at the college, such as IEEE, ISTE, SAE, ASME or IEI. Eight or more earn 100. From the official IEEE, ISTE and ACM lists, plus the websites of 38 colleges. |
| Awards and recognition | 3% | Half: best official ranking (NIRF 2025 band 101-150: 90; KIRF 2025 ranks 1-5: 80, ranks 6-15: 70; other official national listing 45). Half: awards to the college or its chapters in 2021-26, log scale. Each award earns 1 to 3 points, listed in "Bodies and awards". Magazine rankings do not count. |

**[See the standing of every Keralam college](KERALAM-COLLEGES.md)**, by rank and by district.

The India list uses the same eleven weights, with some different evidence. Its [method table](csv/05-india-rating-method.csv) explains how entrance ranks from different states are compared.

**Bands**

| List | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Keralam colleges | 50 or more | 40 to 50 | 28 to 40 | 18 to 28 | Below 18 |
| India | 55 or more | 42 to 55 | 30 to 42 | 20 to 30 | Below 20 |

A low band can also mean that little evidence was found.

## Worked example: College of Engineering Trivandrum (CET)

| Measure | Mark out of 100 | Weight | Points |
| --- | --- | --- | --- |
| Teaching quality | 84.9 | 14% | 11.88 |
| Research quality | 45.7 | 13% | 5.94 |
| Student quality | 94.3 | 10% | 9.43 |
| Faculty quality | 72.3 | 14% | 10.13 |
| Publication quality | 35.1 | 10% | 3.51 |
| Innovation | 59.1 | 10% | 5.91 |
| Facilities | 38.9 | 7% | 2.72 |
| Alumni | 90.8 | 7% | 6.36 |
| Placements | 84.6 | 10% | 8.46 |
| Professional bodies | 62.5 | 2% | 1.25 |
| Awards and recognition | 85.5 | 3% | 2.56 |
| Total before penalty | | 100% | 68.17 |
| Misconduct penalty | | | −1.11 |
| **Final score** | | | **67.1** |

The marks behind each line are explained on page 24 of the report, and the raw figures are in the [Evidence table](csv/19-evidence.csv).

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
| [Top courses](csv/11-top-courses.csv) | Entry rank 50%, accreditation 25%, college score 25% |

## Limits

- **NBA courses were counted too low for 17 colleges** (note added 27 December 2026). Newer entries in the register were missed. The scores and ranks here have not been recalculated, so these colleges are probably placed too low: Amal Jyothi College of Engineering (9, not 4); Government Engineering College Barton Hill (5, not 4); FISAT (6, not 1); SCMS School of Engineering and Technology (6, not 2); Christ College of Engineering (5, not 0); Albertian Institute (AISAT) (4, not 3); Marian Engineering College (5, not 4); Muthoot Institute (MITS) (6, not 5); LBS Institute of Technology for Women (4, not 0); Vidya Academy, Thalakkottukara (2, not 0); Rajadhani Institute of Engineering and Technology (3, not 0); Toc H Institute (2, not 0); Vimal Jyothi Engineering College (6, not 1); Jyothi Engineering College (7, not 5); IES College of Engineering (3, not 0); Sahrdaya College (6, not 5); Mangalam College of Engineering (5, not 1). The [Keralam directory](../../keralam-colleges-2026/README.md) uses the corrected counts.
- **Missing figures count against a college.** The ratings table shows how many of the eleven measures rest on direct evidence. Below 8, treat the score as a rough guide.
- **The retraction rule is severe for small colleges.** One retraction can remove more papers than a college published. Retractions do not prove wrongdoing.
- **Mahatma Gandhi University is placed too high in the India innovation ranking.** The table uses income the university declared, and its annual accounts show far less.
- **The University of Rajasthan and the Central University of Rajasthan may be ranked wrongly** in the National research ranking, because OpenAlex mixes their papers.
- **Placement, salary, patent and income figures** are often declared by the colleges themselves.

In the tables, "My setting" marks a value the authors chose. "Your rule" marks the retraction rule set for this study.

## Files

| File | What it holds | Rows |
| --- | --- | --- |
| [00-disclaimer.csv](csv/00-disclaimer.csv) | What this analysis must not be used for | 6 |
| [01-college-ratings.csv](csv/01-college-ratings.csv) | 130 engineering colleges in Keralam, with the score, band and eleven measures | 130 |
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
| [38-keralam-college-standings.csv](csv/38-keralam-college-standings.csv) | Every Keralam college: rank, district, score, band and rank in India, plus those not rated | 150 |
