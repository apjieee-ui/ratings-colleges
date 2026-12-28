# Ratings of Indian colleges and universities 2026

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ranking tables to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](DISCLAIMER.md).

This repository holds two independent data-driven rankings of higher education in India, and a rated directory of every engineering college and university in Keralam. It has the illustrated reports, the data behind them, and an explanation of how every score is worked out. The figures are as of December 2026.

| Study | Report | Data and explanation |
| --- | --- | --- |
| **Engineering Colleges and Universities of Keralam 2026**: one page for each of 164 institutions, with ratings in ten areas and an overall rating with its range | [PDF, 196 pages](reports/keralam-colleges-2026.pdf) | [keralam-colleges-2026](keralam-colleges-2026/README.md) |
| **Academic Quality Ranking Framework 2026 (Keralam Focus)**: engineering colleges, research, subjects, innovation and postgraduate programmes | [PDF, 63 pages](reports/academic-quality-ranking-framework-2026.pdf) | [academic-quality-framework-2026](academic-quality-framework-2026/README.md) |
| **Administrative Quality Ranking of Indian Universities 2026**: leadership, openness, international standing, finance, innovation and research | [PDF, 45 pages](reports/administrative-quality-ranking-2026.pdf) | [administrative-quality-ranking-2026](administrative-quality-ranking-2026/README.md) |

**The research quality rating can be checked paper by paper.** Every paper, the script and the calculation are public. [How it works](keralam-colleges-2026/research-quality/README.md).

**Colleges can supply their own data.** Publish one open file on your website and it is read every quarter. [How it works](keralam-colleges-2026/open-data/README.md).

## Who comes first

| Ranking | First three, with scores out of 100 |
| --- | --- |
| [Engineering colleges in Keralam](academic-quality-framework-2026/csv/01-college-ratings.csv), 130 rated | College of Engineering Trivandrum (67.1), TKM College of Engineering (64.0), Amal Jyothi College of Engineering, Kanjirappally (53.6) |
| [**Every Keralam college and its standing**](academic-quality-framework-2026/KERALAM-COLLEGES.md) | The full list, by rank and by district |
| [Engineering institutions in India](academic-quality-framework-2026/csv/03-india-engineering-ratings.csv), 490 rated | IIT Bombay (82.7), IIT Madras (81.9), IIT Delhi (81.1) |
| [Research institutions in India](academic-quality-framework-2026/csv/29-national-research-ranking.csv), 1,006 rated | ICRISAT (74.2), IIT Kharagpur (72.4), IIT Delhi (70.1) |
| [Administrative quality](administrative-quality-ranking-2026/csv/01-all-universities.csv), 356 ranked of 1,470 | IIIT Hyderabad (82.7), IIT Kharagpur (78.0), IIT Delhi (74.9) |

The rankings answer different questions, so the same institution can stand high in one and low in another.

## How to use the files

- **To read the findings,** open the PDFs in [reports](reports).
- **To check or change a score,** open the Excel workbook in each study folder. Its method tabs hold the weights, and the scores recalculate.
- **To analyse the data,** use the CSV files. They hold values only, in UTF-8.
- **To understand a score,** read the README in each study folder. Each has a worked example.

## Before you rely on a rank

- These are not official rankings, and they must not be used for formal rankings or admission decisions. The weights are a judgement.
- Many figures are declared by the institutions themselves, and only two were compared with annual accounts.
- A low score or a missing rank can mean that little evidence was found.
- Retractions do not prove wrongdoing.
- The academic study counted too few NBA courses for 17 Keralam colleges, so their scores and ranks there are probably too low. The new directory uses the corrected counts. [Details](academic-quality-framework-2026/README.md#limits).
- Two more errors are known in the academic study: Mahatma Gandhi University is too high in the India innovation ranking, and the national research ranks of the University of Rajasthan and the Central University of Rajasthan may be wrong. [Details](academic-quality-framework-2026/README.md#limits).

If you find a mistake, please open an issue with a link to the correct source.

## Sources and reuse

The main sources are the University Grants Commission register, the National Institutional Ranking Framework (NIRF) and the returns institutions publish for it, OpenAlex, Retraction Watch, the National Board of Accreditation, Keralam entrance and exam results, the Indian patent database, annual accounts, university websites and Wikipedia. The method tables and reports give the links.

Source data stays under the terms of its publisher. The photographs in the academic report are from Wikimedia Commons, under the licences credited on its page 29. No licence has been chosen for the rest of this repository yet.
