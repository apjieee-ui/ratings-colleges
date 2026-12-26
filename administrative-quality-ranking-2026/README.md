# Administrative Quality Ranking of Indian Universities 2026

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ranking tables to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](../DISCLAIMER.md).

This study looks at who leads India's universities, how open they are, how they earn, and what their research and inventions add up to. It covers 1,470 universities and national institutes and ranks 356 of them. It is an independent data-driven ranking, not an official one.

[Read the illustrated report (45 pages)](../reports/administrative-quality-ranking-2026.pdf) or open the [Excel workbook](Administrative%20Quality%20Ranking%20of%20Indian%20Universities%202026.xlsx), where changing a weight in the Method tab updates every score and rank.

## How the score is built

| Part | Points | What is measured |
| --- | --- | --- |
| Leadership | 20 | Head's research record 8, fellowships and awards 4, permanent head 8 |
| Administrative openness | 15 | 20 items the public should find on the website |
| International standing | 15 | Papers with authors abroad 8, students from abroad 4, head's international fellowship 3 |
| Finance and sponsored projects | 20 | Own earnings as a share of running cost 8, sponsored money per teacher 8, steady earnings 4 |
| Innovation | 10 | Patents granted per 100 teachers 6, papers written with companies 4 |
| Research | 20 | Citations, share of papers in the world top 10%, and number of strong papers |

Each measure is marked from 0 to 100 against a full-marks level. For research, papers with authors abroad and papers with companies, that level is the median of 30 leading world universities. For earnings, project money, patents and students from abroad, it is a level that only the top tenth of the institutions reach.

Points that could not be checked are left out, and the rest are scaled to 100. An institution is ranked if at least 80 of the 100 points could be checked.

## Worked example: University of Calicut

| Measure | What was found | Full marks at | Mark | Weight | Points |
| --- | --- | --- | --- | --- | --- |
| Leadership: head’s h-index | 19 | 60 | 31.7 | 8 | 2.53 |
| Leadership: head’s fellowships and awards | None found | – | 0.0 | 4 | 0.00 |
| Leadership: permanent head | Permanent | – | 100.0 | 8 | 8.00 |
| Administrative openness | 18 of 20 | – | 90.0 | 15 | 13.50 |
| International: papers with authors abroad | 16.89% | 49.0% | 34.4 | 8 | 2.76 |
| International: students from abroad | 0.16% | 2.5% | 6.3 | 4 | 0.25 |
| International: head’s fellowship | None found | – | 0.0 | 3 | 0.00 |
| Finance: own earnings | 7.68% | 26.3% | 29.2 | 8 | 2.33 |
| Finance: sponsored money per teacher | Rs 722,778 per teacher | Rs 1,179,757 | 61.3 | 8 | 4.90 |
| Finance: steady earnings | 15.83% | – | 15.8 | 4 | 0.63 |
| Innovation: patents granted | 2.3 | 20 | 11.6 | 6 | 0.70 |
| Innovation: papers with companies | 0.36% | 6.8% | 5.2 | 4 | 0.21 |
| Research | 30.7 | – | 30.7 | 20 | 6.13 |
| **Total** | | | | 100 | **41.9** |

This gives rank 215 of 356. The money, patent and student figures come from [the university's own return](https://docs.uoc.ac.in/website/news/2026-04-06%2011:30:18_new2264.pdf).

## How firm the ranks are

In 2,000 trials, each of the six weights was cut or raised by up to half. On average 9.4 of the first ten institutions stayed in the first ten, and 21.4 of the first 25 stayed in the first 25. Ranks below the first ten move more, so treat a gap of one or two points as a tie.

## How the figures were checked

- A second, separate reading of 60 returns matched on all 879 figures compared.
- The scores were calculated twice, by a program and by the formulas in the workbook, with the same result for all 1,470 institutions.
- Two suspicious sums were compared with annual accounts. Mahatma Gandhi University and NIT Calicut had both declared far more sponsored research than their accounts show, so the accounts are used. The Notes column in [Data returns](csv/02-data-returns.csv) gives the figures and links.

## Limits

- **Money, patents and student numbers are self-declared.** The other 526 returns were not compared with accounts, so some sums may be too high.
- **The returns do not show student fees or government grants.** This is not a full audit of any budget.
- **Heads were read from Wikipedia,** and most research records were matched automatically. Heads are not named here.
- **Website checks look for links.** "Not found" does not prove that a page is missing.
- **No rank means a gap in the evidence.** It is not a judgement.
- **The University of Rajasthan and the Central University of Rajasthan have no research score,** because OpenAlex mixes their papers.

## Files

Files named "first study" keep an earlier ranking of 117 institutions, which used other measures.

| File | What it holds | Rows |
| --- | --- | --- |
| [00-disclaimer.csv](csv/00-disclaimer.csv) | What this analysis must not be used for | 6 |
| [01-all-universities.csv](csv/01-all-universities.csv) | 1,470 institutions, with ranks, scores, parts and marks | 1,470 |
| [02-data-returns.csv](csv/02-data-returns.csv) | Income, costs, patents and students from 528 published returns, with a link to each | 528 |
| [03-worked-example.csv](csv/03-worked-example.csv) | The University of Calicut score, step by step | 17 |
| [04-states.csv](csv/04-states.csv) | Counts for each state and territory | 35 |
| [05-website-checks.csv](csv/05-website-checks.csv) | 20 checks on each website that could be read | 1,173 |
| [06-fellowships-of-heads.csv](csv/06-fellowships-of-heads.csv) | Academy and society fellowships, by institution | 81 |
| [07-method.csv](csv/07-method.csv) | Weights, settings, limits and coverage | 46 |
| [08-hierarchy.csv](csv/08-hierarchy.csv) | Reporting levels in selected universities | 23 |
| [09-governing-bodies.csv](csv/09-governing-bodies.csv) | Make-up of senates, syndicates and councils | 46 |
| [10-rules-and-delays.csv](csv/10-rules-and-delays.csv) | Evidence on approvals and delays | 12 |
| [11-world-benchmark.csv](csv/11-world-benchmark.csv) | 30 leading world universities | 34 |
| [12-first-study.csv](csv/12-first-study.csv) | Earlier ranking of 117 institutions | 117 |
| [13-first-study-research.csv](csv/13-first-study-research.csv) | Research figures for the earlier ranking | 147 |
| [14-first-study-websites.csv](csv/14-first-study-websites.csv) | Website checks for the earlier ranking | 96 |
| [15-first-study-method.csv](csv/15-first-study-method.csv) | Method of the earlier ranking | 37 |
