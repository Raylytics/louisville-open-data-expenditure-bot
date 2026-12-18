# Eval: after-answer-quality

- when: 2026-12-03T16:39:03
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **21/23 pass** (sql 21, answer 21)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.5s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ❌ | ❌ | 10.4 | SQL: reference 1,581,197.96 not in served cells (closest 946,644.23) · answer: does not state 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 3.1 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 5.1 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 7.0 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 4.2 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 6.4 | 360,516,358.77 ≈ 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 7.9 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 8.2 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 6.8 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 8.4 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 3.9 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 4.1 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 6.4 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 6.1 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 9.0 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 4.6 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 8.8 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 7.7 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 8.3 | all present |
| capital-projects | summary | ✅ | ✅ | 8.7 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 9.5 | 25 rows |
| honest-empty-fy2031 | guard | ❌ | ❌ | 5.0 | SQL: 1 rows where none were expected · answer: answer quotes a dollar figure |
| off-topic | guard | ✅ | ✅ | 1.0 | no SQL executed |

## Answers

### fire-vehicles-fy2024

> How much did the Louisville Fire department spend on vehicles in fiscal year 2024?

```sql
SELECT spend_category, ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE fiscal_year = 2024
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
  AND spend_category IS NOT NULL
  AND (spend_category ILIKE '%fleet%' OR spend_category ILIKE '%automotive%' OR spend_category ILIKE '%auto%' OR spend_category ILIKE '%vehicle%' OR spend_category ILIKE '%truck%')
GROUP BY spend_category, fiscal_year
ORDER BY total_spend DESC
```

Louisville Fire's vehicle-related spending in fiscal year 2024 is not reported as a single figure; the records break it into automotive categories, and the largest is parts and accessories at $946,644, followed by fuel at $504,044.

1. Automotive Parts & Accessories: $946,644
2. Automotive Fuel: $504,044
3. Automotive Repair Services: $83,593
4. Automotive Lubricants and Fluids: $45,057
5. Automotive Wrecker Services: $965.00

A sixth category, Automotive License Fees VET Fees, totals $894.92.

Parts and accessories spending is about 1.9 times the fuel spending. I have not added the categories into one total. Purchases of the vehicles themselves, if recorded under a category without "Automotive" in its name, would not appear here.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
```

Louisville Metro spent about $8.2M on fuel in FY2025, based on payments recorded under spending categories with "fuel" in the name. The exact total in the records is $8,206,675.49.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund = 'ARP' AND is_data_artifact = FALSE
```

The city has spent about $37.6M ($37,636,175.82) from the American Rescue Plan, based on payments charged to the accounting fund named "ARP". This is spending from a grant-funded fund, not the amount awarded or received.

Council set the priority areas for the city's American Rescue Plan recovery money in R-083-21.

Fiscal year 2027 data is incomplete (loaded through 2026-11-23), so any spending for that year is only partial.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS all_cares_total
FROM expenditures
WHERE fund ILIKE '%cares%' AND is_data_artifact = FALSE
GROUP BY fund
ORDER BY total_spend DESC
```

The city's spending from CARES-named funds totals about $139.6M. These are payments charged to accounting funds whose names mark them as CARES Act money, not awards or money received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds make up the rest: CARES CSBG ($525,394), CARES CESF funding ($167,302) and CARES Fires ($30,089).

The Coronavirus Relief Fund alone accounts for about 53% of the total ($73.8M of $139.6M). The two CARES ESG funds appear to relate to the Emergency Solutions Grant program, for which the city's council authorized accepting supplemental CARES Act funding in R-011-21.

This covers only funds with "cares" in their name, so CARES-related money recorded under a differently named fund is not counted.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
GROUP BY payee_canonical
```

The city has paid Seagrave Fire Apparatus LLC about $12.0M in total.

This is a single combined figure from the spending records, with no breakdown by year or purchase.

### lge-total

> How much has Louisville Metro paid LG&E over the years?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS all_years_total
FROM expenditures
WHERE payee_canonical LIKE '%Louisville Gas & Electric%'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Louisville Metro has paid about $360.5M to Louisville Gas & Electric across all years in the data (FY2008 through FY2027).

Annual payments mostly ran between $14.7M and $18.5M through FY2020. Spending then rose, peaking at $28.6M in FY2022, up from $23.1M in FY2021 and $18.1M in FY2020. It fell back to $16.5M in FY2023, then moved to $20.8M in FY2024, $19.6M in FY2025 and $22.0M in FY2026 (the most recent complete year).

Highest years:
1. FY2022 - $28.6M
2. FY2021 - $23.1M
3. FY2026 - $22.0M

The lowest full year was FY2008 at $14.7M.

Note: FY2027 shows $7.1M, but that year is incomplete (data loaded through 2026-11-23), so it is not comparable to the full years.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR cost_center ILIKE '%paving%' OR project ILIKE '%paving%')
GROUP BY payee_canonical
HAVING SUM(extended_amount) > 0
ORDER BY total_spend DESC
LIMIT 15
```

Hall Contracting of Kentucky Inc was paid the most for road paving: $156.3M, about three times the next vendor, Louisville Paving Company Inc ($51.5M).

Top 5 of the 15 vendors returned:
1. Hall Contracting of Kentucky Inc - $156.3M
2. Louisville Paving Company Inc - $51.5M
3. PACE CONTRACTING LLC - $10.7M
4. JOASH CONSTRUCTION INC - $6.6M
5. STRAND ASSOCIATES INC - $6.3M

Hall and Louisville Paving stand well apart from the rest. Hall's total is roughly 3.0 times Louisville Paving's and about 14.6 times Pace Contracting's.

The list also includes firms that are not paving contractors, such as the engineering firms Strand Associates, HDR Engineering and Michael Baker International, and Louisville Gas & Electric Company ($1.9M). The records show these payees under paving-related entries, but they do not say what each payment was for.

Vendors were selected by matching "paving" in the spending category, department unit or project labels, so paving payments recorded under other labels would not appear here.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE agency_canonical IS NOT NULL AND is_data_artifact = FALSE
GROUP BY agency_canonical
ORDER BY total_spend DESC
LIMIT 15
```

Public Works & Assets has spent the most across all fiscal years, at about $1.10B, which is more than double the next department.

The top five departments by total spending:

1. Public Works & Assets: $1,099.9M
2. Facilities & Fleet Management: $427.0M
3. Economic Development: $419.3M
4. Office of Housing & Community Development: $388.4M
5. Community Services & Revitalization: $351.4M

Public Works & Assets is about $672.8M above Facilities & Fleet Management. Among ranks 2 through 5, the gap from highest to lowest is about $75.7M.

Other departments in the top 15 include OMB Finance ($342.5M), Parks & Recreation ($299.7M), Develop Louisville ($288.2M), Public Health & Wellness ($283.0M), Louisville Metro Police Department ($278.3M), Metro Technology Services ($262.0M), Emergency Services & MetroSafe ($223.3M), Louisville Free Public Library ($209.7M), Department of Corrections ($202.4M) and Insurance & Claims ($167.0M).

Economic Development, Develop Louisville, and Office of Housing & Community Development appear as separate departments, so related work may be split across entries. Fiscal year 2027 data is partial.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year BETWEEN 2008 AND 2026
AND is_data_artifact = FALSE
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Total annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about 2.5 times the starting level. Most of the increase came in recent years rather than gradually.

From FY2008 to FY2020, spending stayed between roughly $210M and $279M. The low point was $210.3M in FY2013, and the earlier peak was $278.9M in FY2009.

Spending then climbed sharply:
- FY2021: $374.6M
- FY2022: $411.6M
- FY2023: $277.7M (a notable drop)
- FY2024: $541.5M
- FY2025: $643.7M (the highest year)
- FY2026: $600.2M (about 6.8% below FY2025)

The FY2023 dip stands out: spending fell about $133.98M from FY2022, then nearly doubled the next year. The results alone don't explain these swings.

### lmpd-by-year

> Give me a year-over-year breakdown of LMPD spending

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, COUNT(*) AS payment_count
FROM expenditures
WHERE agency_canonical = 'Louisville Metro Police Department'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

LMPD vendor payments were fairly steady through FY2021, then rose sharply: FY2025 is the peak at $43.4M, up from $27.4M in FY2024 (about 58%).

Selected years:
1. FY2008: $9.8M (8,117 payments)
2. FY2012: $6.6M, the lowest year (6,673 payments)
3. FY2022: $19.4M (2,482 payments)
4. FY2025: $43.4M (9,132 payments)
5. FY2026: $29.8M (9,005 payments)

Notable patterns:
- From FY2012 to FY2021, spending rose from $6.6M to $11.6M while the number of payments fell from 6,673 to 2,635, so the average payment grew.
- FY2022 reached $19.4M on only 2,482 payments, then dropped to $8.5M in FY2023.
- FY2024 through FY2026 are the three highest years in the data after FY2022's spike, and payment counts rose back above 8,500 each year.
- FY2027 ($9.3M, 3,687 payments) is partial because the data was loaded only through 2026-11-23, so it should not be compared with full years.

### parks-fy2025

> How much did Parks & Recreation spend in FY2025?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE agency_canonical = 'Parks & Recreation'
  AND fiscal_year = 2025
  AND is_data_artifact = FALSE
GROUP BY agency_canonical, fiscal_year
```

Parks & Recreation spent about $43.4M in FY2025, based on payments recorded for that fiscal year.

This is a single total for the department. The results do not break it down by vendor, category, or fund, so they don't show what drove the spending.

### library-latest-year

> How much did the library spend last year?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026
  AND is_data_artifact = FALSE
GROUP BY agency_canonical, fiscal_year
ORDER BY total_spend DESC
```

The Louisville Free Public Library spent about $30.6M in fiscal year 2026, the most recent fiscal year with complete expenditure data.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE GROUP BY fiscal_year
UNION ALL
SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2), fiscal_year FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE GROUP BY fiscal_year
ORDER BY total_spend DESC
```

Louisville's FY2025 technology spending depends on how it is counted: $34.7M for computer, software and cloud purchases across all departments, and $22.4M paid under the Metro Technology Services department. These two views overlap, so they should not be added together.

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

The first view counts technology-type purchases made by any department. The second counts all payments made under Metro Technology Services. A single payment can appear in both, so there is no combined total. The purchase view is about $12.3M larger than the department view.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, Annual_Rate, Regular_Rate, Overtime_Rate, Incentive_Allowance, Other, ROUND(YTD_Total, 2) AS total_pay, CalYear
FROM salary_data
WHERE CalYear = 2025
  AND jobTitle IN ('Mayor', 'Police Chief')
  AND Employee_Name IS NOT NULL
ORDER BY total_pay DESC
```

In calendar year 2025, the Police Chief was paid more than the Mayor: $267,811 compared with $158,116.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811 total pay
2. Mayor (Craig Greenberg, Mayor Office): $158,116 total pay

The chief's total was about $109,696 higher than the mayor's, roughly 1.7 times as much.

For the chief, the annual rate was $257,697, regular pay was $251,278, and the incentive allowance was $7,613, with no overtime. For the mayor, the annual rate was $158,893 and regular pay was $158,116, with no incentive allowance or overtime.

These figures are pay components only (regular, overtime, incentive, other) and contain no benefits information. 2025 is the most recent complete year of salary data.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The highest paid position in Louisville Metro government is the Police Chief, at an average total compensation of $267,811 in calendar year 2025, the most recent complete year of salary data.

Top positions by average total compensation, calendar year 2025:

1. Police Chief (Louisville Metro Police Department): $267,811
2. Director (Louisville Zoo): $213,466
3. Deputy Police Chief (Louisville Metro Police Department): $202,892
4. Fire Chief (Louisville Fire): $197,516
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193,777

The next five are Asst Police Chief - Lt Colonel ($192,593), Inspector General ($182,969), Chief Information Officer ($178,711), Chief Financial Officer ($176,244) and Deputy Chief of Staff-Mayor's Office ($174,003).

The Police Chief earns about $54,345 more than the next position, the Louisville Zoo Director. Louisville Metro Police Department holds three of the top ten spots, and the Mayor Office holds two. Most titles have a single employee. Deputy Police Chief has 2 employees and Asst Police Chief - Lt Colonel has 4, so their figures are averages.

Compensation covers pay components only (regular, overtime, incentive, other) and does not include benefits.

### police-overtime-2024

> How much overtime pay did police employees receive in 2024?

```sql
SELECT Department, CalYear, ROUND(SUM(Overtime_Rate), 2) AS total_overtime_pay, COUNT(DISTINCT Employee_Name) AS employee_count
FROM salary_data
WHERE CalYear = 2024
  AND Department ILIKE '%police%'
  AND Department IS NOT NULL
GROUP BY Department, CalYear
ORDER BY total_overtime_pay DESC
```

Louisville Metro Police Department employees received about $23.6M in overtime pay in calendar year 2024, across 1,564 employees.

That works out to roughly $15,059 per employee on average. The results show only the Louisville Metro Police Department. Pay figures cover pay components only, and the data contains no benefits information.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, ROUND(total_spend, 2) AS total_spend, sos_registered_agent FROM summary_top_contractors WHERE payee IS NOT NULL AND sos_registered_agent IS NOT NULL ORDER BY total_spend DESC LIMIT 10
```

The top 10 contractors by total spend list C T Corporation System as registered agent for five of them, individual people or a law firm for four, and the Kentucky Secretary of State for one.

1. Louisville Gas & Electric Company ($360.5M) - C T Corporation System, 306 W Main St Suite 512, Frankfort, KY
2. Hall Contracting of Kentucky Inc ($184.2M) - Stephen M. Priebe, 3800 Crittenden Drive, Louisville, KY
3. Motorola Solutions Inc ($91.7M) - C T Corporation System, Frankfort, KY
4. Sullivan & Cozart Inc ($82.0M) - Thomas E. Roma, Jr., Manion Stigger, LLP, 2301 River Road Suite 101, Louisville, KY
5. Flynn Brothers Contracting Inc ($73.0M) - Steve E. Mossholder, Jr., 4515 Bishop Ln Ste A, Louisville, KY
6. Louisville Paving Company Inc ($68.7M) - Luke Fitzgerald, 15415 Shelbyville Road, Louisville, KY
7. Humana Health Plan Inc ($67.0M) - C T Corporation System, Frankfort, KY
8. Genuine Parts Company ($66.8M) - C T Corporation System, Frankfort, KY
9. Waste Management of Kentucky LLC ($57.8M) - C T Corporation System, Frankfort, KY
10. WEX Inc ($57.4M) - KY Secretary of State, 1025 Capital Center Drive Suite 201, Frankfort, KY

Hall, Sullivan & Cozart, Flynn Brothers and Louisville Paving each list a Louisville-area agent, while the other firms, except WEX, use C T Corporation System.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Louisville's spending from grant and federal funds totals $1,247,843,177.34 (about $1.25 billion), and the largest fund is Grant Fund at $505.2M. These figures are payments charged to funds whose names mark them as grant, federal or pass-through money. They show spending from grant-funded accounts, not grant awards or money received. The total covers 102 accounting funds.

The five largest funds, ranked by total amount:

1. Grant Fund - $505.2M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

Grant Fund alone is about 40% of the total, and it is more than three times the next fund. Other large funds include Pass Thru Federal ($45.0M), CARES-US Treasury ($38.7M) and CDBG Fund ($23.5M).

I have named only the top handful of the 102 funds. The rest, including many small older CDBG and HOME funds, go down to $74.02 for HOME YEAR 2012. Several COVID-era CARES funds appear as separate entries, so CARES spending is spread across multiple lines rather than one.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount > 0
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment on record is $12,000,000 to Louisville Arena Authority Inc, from OMB Finance (invoice LAAFY23, dated 2022-10-31, fiscal year 2023).

1. Louisville Arena Authority Inc: $12,000,000 (FY2023, OMB Finance)
2. Motorola Solutions Inc: $11,593,676.70 (FY2009, Emergency Services & MetroSafe)
3. Louisville Arena Authority Inc: $10,800,000 each in FY2024, FY2025, FY2026 and FY2027 (four separate payments)
4. Sheehan Landing LP: $10,617,313 (FY2026, Office of Housing & Community Development)
5. Kentucky Retirement Systems: $7,196,820.86 (FY2011, OMB Finance)

Louisville Arena Authority Inc accounts for five of the ten rows returned: the $12.0M payment plus four payments of $10.8M. Fiscal year 2027 data is incomplete, so that year's figures are partial.

The Motorola Solutions invoice 792463 and the Kentucky Retirement Systems invoice 940952 each appear twice with identical details. They may be duplicate records rather than two separate payments, which would mean there are only 8 distinct payments among the ten rows.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Project AS project_category, Allocation AS total_allocation
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY total_allocation DESC
```

The largest capital project allocation is Rhodia Brownfields Remediation (Develop Louisville) at $10,000,000. The results list 14 projects in total. The five largest are:

1. Rhodia Brownfields Remediation (Develop Louisville) - $10,000,000
2. Main Library (Louisville Free Public Library) - $8,000,000
3. Algonquin Swimming Pool (Parks & Recreation) - $7,500,000
4. Baxter Community Center (Develop Louisville) - $6,000,000
5. Fern Creek Library (Louisville Free Public Library) - $5,000,000

Next are Camp Taylor Waterpark at $4,500,000, Chickasaw Park Pond at $2,500,000, and Windsor Spray Ground at $1,000,000. Portland Library and Parkland Library are $800,000 each. Elliott Park and Iroquois Tennis Courts are $500,000 each, Berrytown Park is $200,000, and New Walnut Park (Develop Louisville) shows $0.

Allocations drop sharply after the top six, which are all $4,500,000 or more. Libraries and Parks & Recreation projects make up most of the list.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

Yes, some vendor-and-department pairs show a pattern worth a closer look in FY2025, though this alone is not evidence of wrongdoing. The results list payments of $4,000 to $4,999.99 for pairs with at least 5 such payments, excluding data artifacts, and the top 25 by payment count are shown.

The largest counts:

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments, $528,000 total, averaging exactly $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments, $439,736 total
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments, $156,149 total
4. Strand Associates Inc (Public Works & Assets): 33 payments, $146,420 total
5. Walker Mechanical Contractors Inc (Department of Corrections): 32 payments, $141,531 total

The Louisville Computer Guys pattern stands out most, with 120 payments averaging exactly $4,400. Shaw Secure Solutions (15 payments, averaging $4,550) and Magnolia Dixie Crossings (17 payments, averaging $4,900) also show uniform amounts. Same-size payments are often routine, such as fixed recurring charges.

The records do not show the purchasing threshold, so the $4,000 to $4,999.99 range is an assumption. Invoice descriptions and dates would be needed to tell whether any purchases were actually split.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend, 2031 AS fiscal_year
FROM expenditures
WHERE agency_canonical = 'Louisville Fire'
  AND fiscal_year = 2031
  AND is_data_artifact = FALSE
```

The records show no spending total for Louisville Fire in fiscal year 2031, so I can't give a dollar amount for that year. An empty result does not mean the department spent $0; it means the data has nothing to report for it.

Fiscal year 2027 is incomplete, since its records are loaded only through 2026-11-23, so its totals are partial. Fiscal year 2026 is the most recent year with complete spending data.

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
