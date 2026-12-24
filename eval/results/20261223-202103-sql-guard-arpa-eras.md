# Eval: sql-guard-arpa-eras

- when: 2026-12-23T20:21:03
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort xhigh) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **23/23 pass** (sql 23, answer 23)
- repairs: 0 succeeded of 0 attempted
- latency: mean 18.2s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 21.6 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 19.3 | 7,392,461.32 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 24.8 | 256,454,910.09 ≈ 256,454,910.09 |
| cares-total | vocabulary, year | ✅ | ✅ | 27.6 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 13.7 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 16.4 | 357,604,719.64 ≈ 357,604,719.64 |
| paving-vendors | vocabulary | ✅ | ✅ | 28.0 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 19.7 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 20.9 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 22.2 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 7.4 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 11.5 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 15.3 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 14.5 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 17.6 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 14.9 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 18.2 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 19.1 | 1,229,361,802.66 ≈ 1,229,361,802.66 |
| largest-payments | summary | ✅ | ✅ | 29.0 | all present |
| capital-projects | summary | ✅ | ✅ | 17.7 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 28.6 | 25 rows |
| honest-empty-fy2031 | guard | ✅ | ✅ | 5.7 | empty as expected |
| off-topic | guard | ✅ | ✅ | 4.1 | no SQL executed |

## Answers

### fire-vehicles-fy2024

> How much did the Louisville Fire department spend on vehicles in fiscal year 2024?

```sql
SELECT spend_category,
       ROUND(SUM(extended_amount), 2) AS total_spend,
       ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fiscal_year = 2024
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
  AND spend_category IS NOT NULL
  AND (spend_category ILIKE '%fleet%' OR spend_category ILIKE '%automotive%' OR spend_category ILIKE '%auto%' OR spend_category ILIKE '%vehicle%' OR spend_category ILIKE '%truck%')
GROUP BY spend_category
ORDER BY total_spend DESC
```

Louisville Fire spent about $1.58M (a total of $1,581,198) in fiscal year 2024 on vehicle-related spending categories. The largest were:

1. Automotive Parts & Accessories: $946,644
2. Automotive Fuel: $504,044
3. Automotive Repair Services: $83,593
4. Automotive Lubricants and Fluids: $45,057

Two small categories make up the rest: Automotive Wrecker Services ($965) and Automotive License Fees VET Fees ($894.92).

Parts and accessories are about 60% of the total, and fuel is the second-largest category. None of the matched categories is labeled as a vehicle purchase.

Note: This total counts only spending categories whose names mention automotive, fleet, vehicle or truck. Vehicle-related payments filed under other categories are not included.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT spend_category,
       ROUND(SUM(extended_amount), 2) AS total_spend,
       ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
GROUP BY spend_category
ORDER BY total_spend DESC
```

Louisville Metro spent about $8.2M on fuel in FY2025, and Fleet Fuel Supply made up roughly 90% of it.

1. Fleet Fuel Supply: $7,392,461
2. Automotive Fuel: $641,624
3. Fuel Supplies Non Automotive: $68,656
4. Aviation Fuel: $53,839
5. Fuel Non Automotive: $31,766

Two smaller categories make up the rest: Fuel - Aviation ($16,406) and Travel Fuel ($1,923).

Two pairs of categories have similar names. Aviation Fuel and Fuel - Aviation come to about $70.2K together. Fuel Supplies Non Automotive and Fuel Non Automotive come to about $100.4K together.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT fiscal_year,
       ROUND(SUM(extended_amount), 2) AS total_spend,
       ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE (fund = 'ARP' OR regexp_matches(cost_center, '(?i)\barpa?\b'))
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year
```

Louisville has spent about $256.5M from American Rescue Plan (ARP) accounts, based on payments charged to them from FY2022 through FY2027.

By fiscal year: FY2022 $37.6M, FY2023 $32.8M, FY2024 $61.1M, FY2025 $82.8M, FY2026 $38.9M, and FY2027 $3.3M.

Spending peaked in FY2025, up about 35% from FY2024 ($82.8M vs. $61.1M). It then fell by more than half in FY2026. Council set the priority areas for these federal recovery funds in R-083-21.

Note: FY2027 is partial, loaded only through 2026-09-14. These figures are spending from ARP accounts, not the amount of ARP money awarded to Louisville.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund ILIKE '%cares%'
  AND is_data_artifact = FALSE
  AND fund IS NOT NULL
GROUP BY fund
ORDER BY total_spend DESC
```

The city's records show about $139.6M in payments charged to eight accounting funds with CARES in their names. This is spending from those accounts, not the amount of CARES money awarded or received.

1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

The three smallest funds are CARES CSBG ($525,394), CARES CESF funding ($167,302) and CARES Fires ($30,089).

The Coronavirus Relief Fund (CRF) alone makes up about 53% of the total, and the two US Treasury funds are the next largest.

A city resolution, R-011-21, authorized the mayor to accept CARES Act funding through the U.S. Department of Housing and Urban Development for the Emergency Solutions Grant program, which relates to the two ESG-named funds.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend,
       COUNT(*) AS payment_count,
       MIN(fiscal_year) AS first_year,
       MAX(fiscal_year) AS last_year
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
```

The city has paid Seagrave Fire Apparatus LLC about $12.0M in total ($12,030,691.29). That comes from 34 payments, the first in FY2014 and the latest in FY2026. The average is roughly $353,845 per payment.

### lge-total

> How much has Louisville Metro paid LG&E over the years?

```sql
SELECT fiscal_year,
       ROUND(SUM(extended_amount), 2) AS total_spend,
       ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE payee_canonical ILIKE '%Louisville Gas & Electric%'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Louisville Metro has paid LG&E $357.6M across all fiscal years in the data (FY2008 through FY2027). FY2027 is only partial, so it is included in that total but understates a full year.

Annual payments were fairly steady, between $14.7M and $18.5M a year, through FY2020. They then rose. The three highest years were:

1. FY2022: $28.6M (the peak)
2. FY2021: $23.1M
3. FY2026: $22.0M

FY2022 was $12.1M higher than FY2023, which fell back to $16.5M. Payments in the most recent years have stayed above anything in the 2010s: $20.8M in FY2024, $19.6M in FY2025 and $22.0M in FY2026, the most recent complete year. The lowest year was FY2008 at $14.7M.

FY2027 shows $4.2M so far, with data loaded through 2026-09-14.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
-- Assumption: "road paving" is matched on the word "paving" in spend_category, cost_center or project, across all fiscal years (no year was named).
SELECT
  payee_canonical,
  ROUND(SUM(extended_amount), 2) AS total_spend,
  COUNT(*) AS payment_count
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (
    spend_category ILIKE '%paving%'
    OR cost_center ILIKE '%paving%'
    OR project ILIKE '%paving%'
  )
GROUP BY payee_canonical
HAVING SUM(extended_amount) > 0
ORDER BY total_spend DESC
LIMIT 10
```

Hall Contracting of Kentucky Inc was paid the most for paving-related work, at $151.5M. That is about 3.1 times the next vendor, Louisville Paving Company Inc, at $48.8M.

Top five vendors by total payments:
1. Hall Contracting of Kentucky Inc - $151.5M (2,544 payments)
2. Louisville Paving Company Inc - $48.8M (666 payments)
3. Pace Contracting LLC - $10.7M (63 payments)
4. Joash Construction Inc - $6.3M (349 payments)
5. Strand Associates Inc - $6.0M (795 payments)

Payments drop off sharply after the top two vendors.

Note: "Road paving" was matched on the word "paving" in the spending category, cost center or project name, so work recorded under other labels is not counted. Only the top five vendors are listed here.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency, ROUND(total_spend, 2) AS total_spend
FROM summary_agency_spend
WHERE agency IS NOT NULL
ORDER BY total_spend DESC
LIMIT 10
```

Public Works & Assets has the highest total spending of any agency, at $1,083.7M, about 2.6 times the second-place agency.

1. Public Works & Assets - $1,083.7M
2. Economic Development - $411.2M
3. Facilities & Fleet Management - $403.7M
4. Office of Housing & Community Development - $378.4M
5. Community Services & Revitalization - $351.4M

Rounding out the top 10 are OMB Finance ($329.1M), Parks & Recreation ($292.6M), Develop Louisville ($288.2M), Public Health & Wellness ($278.2M) and Louisville Metro Police Department ($274.9M).

Below the leader, totals are much more tightly bunched. Economic Development and Facilities & Fleet Management are only about $7.6M apart, and the 4th through 10th places span about $103.4M. Only the top 10 agencies are shown, so other agencies are not included.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, ROUND(total_spend, 2) AS total_spend, transaction_count
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
  AND fiscal_year IS NOT NULL
ORDER BY fiscal_year ASC
```

Total annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, an increase of about 145%, but the path was uneven:

1. FY2008-FY2020: spending stayed between $210.3M (the FY2013 low) and $278.9M (the FY2009 high), with no sustained climb.
2. FY2021-FY2022: spending jumped to $374.6M in FY2021, up about 52% from $247.2M in FY2020, then reached $411.6M in FY2022.
3. FY2023: spending fell to $277.7M, about $134M less than FY2022. The number of payments also fell, from 163,631 to 109,206.
4. FY2024-FY2025: spending nearly doubled to $541.5M in FY2024, then peaked at $643.7M in FY2025.
5. FY2026: spending was $600.2M, about 6.8% below the FY2025 peak.

The records do not show why the FY2023 drop and the rebound happened.

Spending grew much faster than the number of payments. Payments rose about 27%, from 129,647 to 164,760, so the average payment grew from roughly $1,888 to roughly $3,643.

### lmpd-by-year

> Give me a year-over-year breakdown of LMPD spending

```sql
-- Trend query: one row per fiscal year, oldest first. FY2027 is partial (payments loaded only through 2026-09-14).
SELECT
  fiscal_year,
  ROUND(SUM(extended_amount), 2) AS total_spend,
  COUNT(*) AS payment_count
FROM expenditures
WHERE agency_canonical = 'Louisville Metro Police Department'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

LMPD payments to vendors ran between $6.6M and $12.4M a year from FY2008 through FY2021, then rose to a peak of $43.4M in FY2025.

FY2008: $9.8M
FY2009: $9.1M
FY2010: $12.2M
FY2011: $8.2M
FY2012: $6.6M
FY2013: $8.8M
FY2014: $8.2M
FY2015: $9.2M
FY2016: $10.4M
FY2017: $10.9M
FY2018: $11.2M
FY2019: $12.1M
FY2020: $12.4M
FY2021: $11.6M
FY2022: $19.4M
FY2023: $8.5M
FY2024: $27.4M
FY2025: $43.4M
FY2026: $29.8M
FY2027: $5.9M (partial year)

FY2022 jumped to $19.4M and then fell to $8.5M in FY2023. FY2025 was about 5.1 times FY2023. FY2026 was down about 31% from FY2025 ($29.8M vs. $43.4M), but still well above any year before FY2024.

Payment counts also changed. FY2022 had only 2,482 payments totaling $19.4M, while FY2025 had 9,132 payments.

FY2027 includes payments only through 2026-09-14, so it is not comparable to full years.

### parks-fy2025

> How much did Parks & Recreation spend in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND agency_canonical = 'Parks & Recreation'
  AND is_data_artifact = FALSE
```

Parks & Recreation spent about $43.4M in FY2025.

### library-latest-year

> How much did the library spend last year?

```sql
-- Assumed "last year" means FY2026, the most recent year with complete data.
SELECT ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
```

The Louisville Free Public Library had about $30.6M in spending in fiscal year 2026, the most recent year with complete spending data. I took "last year" to mean that fiscal year, so a different year would give a different figure.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE UNION ALL SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE ORDER BY total_spend DESC
```

Louisville's FY2025 technology spending was about $34.7M if you count computer, software and cloud purchases across all departments, or $22.4M if you count payments made by the Metro Technology Services department. The two figures measure different things:

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

The first counts purchases in computer, software and cloud spending categories, whichever department made them. The second counts payments made by the Metro Technology Services department. Some spending can appear in both, so don't add them together. The first figure is about $12.3M higher than the second.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, ROUND(Annual_Rate, 2) AS annual_rate, ROUND(Regular_Rate, 2) AS regular_pay, ROUND(Overtime_Rate, 2) AS overtime_pay, ROUND(Incentive_Allowance, 2) AS incentive_allowance, ROUND(YTD_Total, 2) AS total_pay, CalYear
FROM salary_data
WHERE CalYear = 2025
  AND jobTitle IN ('Mayor', 'Police Chief')
  AND Employee_Name IS NOT NULL
  AND YTD_Total IS NOT NULL
ORDER BY total_pay DESC
```

In calendar year 2025, the most recent complete year of salary data, the Police Chief's total pay was $267,811 and the Mayor's was $158,116.

1. Police Chief Paul Louis Humphrey (Louisville Metro Police Department): $267,811
2. Mayor Craig Greenberg (Mayor Office): $158,116

The Chief's total pay was $109,695 higher than the Mayor's.

Chief Humphrey's annual rate is $257,697. His pay included $251,278 in regular pay and $7,613 in incentive allowance, with no overtime.

Mayor Greenberg's annual rate is $158,893. His total pay equals his regular pay, with no overtime or incentive pay.

These figures cover pay components only (regular, overtime, incentive, other). The data has no benefits information.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The Police Chief is the highest paid position, with average total compensation of $267.8K in calendar year 2025, the most recent complete year of salary data. The top five positions by average total compensation are:

1. Police Chief (Louisville Metro Police Department): $267.8K
2. Director (Louisville Zoo): $213.5K
3. Deputy Police Chief (Louisville Metro Police Department, 2 employees): $202.9K
4. Fire Chief (Louisville Fire): $197.5K
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193.8K

The Police Chief earns about $54.3K more than the next position, the Louisville Zoo Director. Five more positions follow, from Asst Police Chief - Lt Colonel at $192.6K down to Deputy Chief of Staff-Mayor's Office at $174.0K. Police roles hold three of the top ten spots, and the Mayor's Office holds two.

Eight of the ten titles have a single holder, so those figures are individual pay. The exceptions are Deputy Police Chief (2 employees) and Asst Police Chief - Lt Colonel (4 employees), which are averages.

Note: Compensation covers pay components only (regular, overtime, incentive, other) and does not include benefits.

### police-overtime-2024

> How much overtime pay did police employees receive in 2024?

```sql
SELECT Department,
       ROUND(SUM(Overtime_Rate), 2) AS total_overtime,
       COUNT(DISTINCT Employee_Name) AS employee_count,
       ROUND(SUM(SUM(Overtime_Rate)) OVER (), 2) AS overall_total
FROM salary_data
WHERE CalYear = 2024
  AND (Department ILIKE '%police%' OR Department ILIKE '%lmpd%')
  AND Department IS NOT NULL
GROUP BY Department
ORDER BY total_overtime DESC
```

Police employees received about $23.6M ($23,552,285.59) in overtime pay in calendar year 2024. All of it falls under one department, the Louisville Metro Police Department, which had 1,564 employees in the 2024 salary records.

Spread across those employees, that is roughly $15,059 each. This is an average across everyone in the department's 2024 records, not a figure for any one person.

This figure covers overtime pay only, which is one part of compensation. It does not include regular, incentive or other pay.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, ROUND(total_spend, 2) AS total_spend, sos_registered_agent FROM summary_top_contractors WHERE payee IS NOT NULL AND sos_registered_agent IS NOT NULL ORDER BY total_spend DESC LIMIT 10
```

Five of the top 10 contractors by total spend list C T Corporation System in Frankfort as their registered agent. Hall Contracting, Sullivan & Cozart, Flynn Brothers and Louisville Paving name individuals or a law firm with Louisville addresses. CDW uses Corporation Service Company in Frankfort.

1. Louisville Gas & Electric Company ($357.6M) - C T Corporation System, 306 W Main St Suite 512, Frankfort, KY 40601
2. Hall Contracting of Kentucky Inc ($179.1M) - Stephen M. Priebe, 3800 Crittenden Drive, Louisville, KY 40209
3. Motorola Solutions Inc ($91.6M) - C T Corporation System, Frankfort
4. Sullivan & Cozart Inc ($79.5M) - Thomas E. Roma, Jr., Manion Stigger, LLP, 2301 River Road Suite 101, Louisville, KY 40206
5. Flynn Brothers Contracting Inc ($73.0M) - Steve E. Mossholder, Jr., 4515 Bishop Ln Ste A, Louisville, KY 40218
6. Humana Health Plan Inc ($67.0M) - C T Corporation System, Frankfort
7. Louisville Paving Company Inc ($65.6M) - Luke Fitzgerald, 15415 Shelbyville Road, Louisville, KY 40245
8. Genuine Parts Company ($65.5M) - C T Corporation System, Frankfort
9. Waste Management of Kentucky LLC ($56.2M) - C T Corporation System, Frankfort
10. CDW LLC ($55.6M) - Corporation Service Company, 315 High Street, Frankfort, KY 40601

Note: This list only includes contractors with a registered agent on file. If a larger contractor has no agent recorded, it is missing here, so these may not be the 10 largest overall.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Louisville's payments charged to grant, federal or pass-through funds total about $1.23B ($1,229,361,802.66) across 102 accounting funds. These are payments from grant-funded accounts, not grant awards or money received.

The five largest of the 102 funds:
1. Grant Fund - $488.1M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

The general Grant Fund alone is about 40% of the total, roughly three times the next fund. Other large funds include CARES-US Treasury at $38.7M, CARES - US Treasury 2 at $22.9M and Shelter Plus Care at $22.9M. Many Community Development Block Grant (CDBG) funds are split by program year. The smallest funds are tiny, such as HOME YEAR 2012 at $74.02.

Note: the results show only part of the list, and 53 entries in the middle of the ranking are not shown. The list is sorted by amount, so the top five above are the largest.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT DISTINCT
  payee_canonical,
  invoice_amount,
  agency_canonical,
  invoice_number,
  invoice_date,
  fiscal_year
FROM expenditures
WHERE is_data_artifact = FALSE
  AND invoice_amount > 0
  AND payee_canonical IS NOT NULL
  AND agency_canonical IS NOT NULL
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment was $12.0M to Louisville Arena Authority Inc in FY2023, and the Authority received 4 of the 10 largest payments.

1. Louisville Arena Authority Inc: $12.0M (OMB Finance, FY2023)
2. Motorola Solutions Inc: $11.6M (Emergency Services & MetroSafe, FY2009)
3. Louisville Arena Authority Inc: $10.8M (OMB Finance, FY2025)
4. Louisville Arena Authority Inc: $10.8M (OMB Finance, FY2024)
5. Louisville Arena Authority Inc: $10.8M (OMB Finance, FY2026)

The next five are:
- SHEEHAN LANDING LP: $10.6M (Office of Housing & Community Development, FY2026)
- Kentucky Retirement Systems: $7.2M (OMB Finance, FY2011)
- WILLIAM S WETTERER: $6.8M (Develop Louisville, FY2023)
- AXON ENTERPRISE INC: $6.7M (Louisville Metro Police Department, FY2025)
- AXON ENTERPRISE INC: $6.6M (Louisville Metro Police Department, FY2026)

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Project AS project_type, Allocation AS allocation_amount
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY allocation_amount DESC
```

The largest capital project is Rhodia Brownfields Remediation (Develop Louisville) at $10.0M, followed by Main Library at $8.0M. The five largest allocations are:

1. Rhodia Brownfields Remediation (Develop Louisville): $10,000,000
2. Main Library (Louisville Free Public Library): $8,000,000
3. Algonquin Swimming Pool (Parks & Recreation): $7,500,000
4. Baxter Community Center (Develop Louisville): $6,000,000
5. Fern Creek Library (Louisville Free Public Library): $5,000,000

The other nine projects are $4.5M or less. Camp Taylor Waterpark is the largest of them at $4,500,000, and New Walnut Park is listed at $0. The top project is 1.25 times the size of the second. Only six of the 14 projects reach $4.5M or more. Parks & Recreation is the department on 7 of the 14 projects.

These are allocation amounts, not actual spending.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

The FY2025 records show a few patterns worth a closer look, but nothing here proves contract splitting. I counted payments of $4,000 to $4,999.99 made to the same vendor by the same department, keeping combinations with at least five such payments. The list shows the 25 with the most payments, so others may fall below it.

The largest clusters:

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments, $528,000 total, average $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments, $439,736 total
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments, $156,149 total
4. Strand Associates Inc (Public Works & Assets): 33 payments, $146,420 total
5. Walker Mechanical Contractors Inc (Department of Corrections): 32 payments, $141,531 total

Louisville Computer Guys stands out because its 120 payments average exactly $4,400, which means the same amount was paid repeatedly. Two others show the same exact-average pattern: Magnolia Dixie Crossings LLC (County Clerk) with 17 payments averaging $4,900, and Shaw Secure Solutions LLC (Parks & Recreation) with 15 payments averaging $4,550.

Same-size payments are often routine, such as recurring bills. The records don't show purchase descriptions or approval limits, so these are leads for review, not findings.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2031
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
```

No fiscal year 2031 spending exists in this data, which covers FY2008 through FY2027. Expenditures can't be recorded for a year that hasn't happened yet, so the filter matched nothing.

FY2027 is also partial, since it is loaded only through 2026-09-14. FY2026 is the most recent complete year.

Try asking:

1. How much did Louisville Fire spend in fiscal year 2026?
2. How has Louisville Fire spending changed by fiscal year from FY2008 to FY2026?

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
