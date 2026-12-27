# How a college can supply its own data

> [!WARNING]
> **Disclaimer.** This is an independent data-driven analysis, not an official ranking or rating. Do not use it for formal rankings, admission or counselling decisions, hiring, funding, accreditation or any other official purpose. Students should not use the ratings to make admission decisions. Use the insights together with feedback from several other sources. [Read the full disclaimer](../../DISCLAIMER.md).

Publish one open file, `keralam-data.csv`, on your college website. A program finds it, reads it and checks it every quarter. Nothing has to be sent to anyone.

## In five steps

1. **Start from your file.** Open `starter-files/<your KEAM code>/keralam-data.csv`. It already holds your approved seats and accreditation. Check them, fill in what you have, and leave the rest blank. [example.csv](example.csv) shows a filled file for an invented college.
2. **Put it on your website** at the top level: `https://www.yourcollege.ac.in/keralam-data.csv`. If you cannot, put a plain link to it on the home page. The link must end in `keralam-data.csv`.
3. **Give evidence.** In `evidence_url`, put the address of an open page or text PDF, on your own site or an official one, that shows the same figure.
4. **Keep it open.** Use https with a valid certificate. No password, form or human check, and no block in robots.txt.
5. **Update it every quarter.** Change the value and the `updated_on` date. Keep the older years.

| File in place by | Files are read |
| --- | --- |
| 31 March 2027 | first week of April 2027 |
| 30 June 2027 | first week of July 2027 |
| 30 September 2027 | first week of October 2027 |
| 31 December 2027 | first week of January 2028 |

## The format

CSV in UTF-8, with this first line:

```
field,item,period,value,evidence_url,updated_on
```

Numbers have no commas or units. Dates are written `2027-06-30`. For results and placements, the item is the degree, such as `B.Tech`. For courses, it is the degree and the course, such as `B.Tech Civil engineering`.

| field | What to enter as the value | Type | period | Needs an item |
| --- | --- | --- | --- | --- |
| `inst.name` | Name of the institution | text | blank |  |
| `inst.keam_code` | Code in the KEAM list | text | blank |  |
| `inst.aicte_id` | AICTE permanent ID | text | blank |  |
| `inst.founded` | Year founded | number | blank |  |
| `inst.autonomous_until` | Last academic year of autonomous status | text | blank |  |
| `inst.ror_id` | Research organisation ID, from ror.org | text | blank |  |
| `course.seats` | Approved seats, one row for each course | number | academic year | yes |
| `course.admitted` | Students admitted, one row for each course | number | academic year | yes |
| `accreditation.nba` | Date the NBA accreditation of a course ends | date | blank | yes |
| `accreditation.naac_grade` | NAAC grade | text | blank |  |
| `accreditation.naac_until` | Date the NAAC grade ends | date | blank |  |
| `result.registered` | Final-year students registered for the exam | number | year | yes |
| `result.passed` | Of these, passed with a degree | number | year | yes |
| `placement.eligible` | Graduates who sought a job | number | year | yes |
| `placement.placed` | Of these, placed | number | year | yes |
| `placement.higher_studies` | Graduates who went on to study | number | year | yes |
| `placement.median_salary_lakh` | Median yearly salary, in lakh rupees | number | year | yes |
| `students.total` | All students enrolled | number | academic year |  |
| `faculty.total` | Full-time teachers | number | academic year |  |
| `faculty.phd` | Of these, with a Ph.D. | number | academic year |  |
| `spending.equipment_lakh` | Yearly spending on library, labs and equipment, in lakh rupees | number | academic year |  |
| `research.funding_lakh` | Sponsored research received, in lakh rupees | number | academic year |  |
| `research.consultancy_lakh` | Consultancy income, in lakh rupees | number | academic year |  |
| `research.phd_awarded` | Ph.D. degrees awarded | number | academic year |  |
| `patent.granted` | Title. The item is the patent number | text | year | yes |
| `startup.registered` | Name. The item is the DPIIT certificate number | text | year | yes |
| `product.made` | What it does. The item is the product or chip | text | year | yes |
| `body.chapter` | Members. The item is the body, such as IEEE | number | year | yes |
| `award.student` | Level or place won. The item is the award | text | year | yes |
| `award.faculty` | As above, for teachers, without names | text | year | yes |
| `award.college` | As above, for the college | text | year | yes |
| `activity.event` | What took place. The item is the event | text | year | yes |
| `facility.main` | One line. The item is the lab or facility | text | blank | yes |
| `alumni.public` | Name of a public figure, with consent. The item is the role | text | blank | yes |
| `photo.campus` | Address of the picture. The item is the credit line | url | blank | yes |

A photograph listed under `photo.campus` is taken as permission to print it with the credit given.

**Leave out personal details:** names of students, phone numbers, e-mail addresses and ID numbers. Name an alumnus only if the person is a public figure and has agreed.

## Check your file before you publish it

You need Python 3.9 or later.

```
python3 keralam_reader.py --file keralam-data.csv --code TVE --site https://www.yourcollege.ac.in --open-evidence
```

| Result | Meaning | Use |
| --- | --- | --- |
| confirmed | It matches an official register | Used in the ratings |
| evidenced | The evidence page is open and shows the value | Used in the ratings, with the link shown |
| declared | The evidence is missing, closed or does not show the value | Shown as declared, not used in the ratings |
| conflict | An official register shows something else | The register is used |
| rejected | The row breaks a rule | Not used; the reason is listed |

The program looks for a figure as text on the evidence page. It does not judge whether the figure is right.

## Reading all the colleges

```
python3 keralam_reader.py --sites sites.csv --registers registers --out results.csv
```

It obeys robots.txt, pauses between requests and never works around a block. PDF evidence also needs the `pdftotext` program.

`sites.csv` lists the website on record for each institution. If yours is missing or wrong, or you find any other mistake, please open an issue with a link to the correct source.
