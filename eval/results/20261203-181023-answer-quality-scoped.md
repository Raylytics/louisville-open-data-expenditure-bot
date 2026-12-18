# Eval: answer-quality-scoped

- when: 2026-12-03T18:10:23
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **23/23 pass** (sql 23, answer 23)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.8s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 9.3 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 5.1 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 5.2 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 7.9 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 7.1 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 7.4 | 360,516,358.77 ≈ 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 7.2 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 8.4 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 7.1 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 8.1 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 3.4 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 4.6 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 7.2 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 6.6 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 8.6 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 4.9 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 9.5 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 7.0 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 8.6 | all present |
| capital-projects | summary | ✅ | ✅ | 8.0 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 10.3 | 25 rows |
| honest-empty-fy2031 | guard | ✅ | ✅ | 3.0 | empty as expected |
| off-topic | guard | ✅ | ✅ | 3.0 | no SQL executed |

## Answers

### fire-vehicles-fy2024

> How much did the Louisville Fire department spend on vehicles in fiscal year 2024?

```sql
SELECT spend_category, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fiscal_year = 2024
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
  AND spend_category IS NOT NULL
  AND (spend_category ILIKE '%fleet%' OR spend_category ILIKE '%automotive%' OR spend_category ILIKE '%auto%' OR spend_category ILIKE '%vehicle%' OR spend_category ILIKE '%truck%')
GROUP BY spend_category
ORDER BY total_spend DESC
```

Louisville Fire spent about $1.58M in fiscal year 2024 on vehicle-related categories, spread across six categories whose names relate to automotive spending.

1. Automotive Parts & Accessories: $946,644
2. Automotive Fuel: $504,044
3. Automotive Repair Services: $83,593
4. Automotive Lubricants and Fluids: $45,057
5. Automotive Wrecker Services: $965

A sixth category, Automotive License Fees VET Fees, added $894.92.

Parts and accessories made up roughly 60% of the total, and fuel was about another third. Repair services, fluids, and the two small categories were minor by comparison.

This covers only categories whose names matched vehicle-related terms, so it may leave out vehicle purchases filed under other categories.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fiscal_year = 2025 AND spend_category ILIKE '%fuel%' AND is_data_artifact = FALSE
GROUP BY fiscal_year
ORDER BY fiscal_year
```

Louisville Metro spent about $8.2M on fuel in FY2025, based on payments in spending categories with "fuel" in the name.

Any fuel purchases recorded under categories without "fuel" in the name are not included.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund = 'ARP' AND is_data_artifact = FALSE AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Payments charged to the ARP fund (an accounting fund for American Rescue Plan money) total about $37.6M, and all of it falls in fiscal year 2022. No other fiscal year shows payments under this fund name.

Council set priority areas for the city's American Rescue Plan recovery funds in R-083-21. This figure is spending from one fund, not the amount of ARP money Louisville received or was allocated.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund ILIKE '%cares%' AND is_data_artifact = FALSE AND fund IS NOT NULL
GROUP BY fund
ORDER BY total_spend DESC
```

Spending from CARES-named funds totals $139.6M. These are payments charged to accounting funds whose names mark them as CARES Act money, not awards or money received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds make up the rest: CARES CSBG ($525,393), CARES CESF funding ($167,302) and CARES Fires ($30,089).

The Coronavirus Relief Fund alone is about 53% of the total. The two Emergency Solutions Grant funds, CARES ESG and ESG CARES I, are much smaller. Resolution R-011-21 authorized the Mayor to accept supplemental CARES Act funding for the Emergency Solutions Grant program.

This covers only funds with "CARES" in the name. Any CARES-related spending recorded under differently named funds is not counted.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

The city has paid Seagrave Fire Apparatus LLC about $12.0M in total ($12,030,691.29), with payments recorded in 9 fiscal years.

Payments by fiscal year:
1. FY2026: $2,474,240
2. FY2014: $2,087,966
3. FY2025: $1,813,219
4. FY2016: $1,588,021
5. FY2023: $1,079,954

The smallest year was FY2024 at $219,563. The other years were FY2020 ($1,137,330), FY2022 ($1,008,404), and FY2019 ($621,995). Payments are uneven from year to year. No payments appear in these results for the other fiscal years.

### lge-total

> How much has Louisville Metro paid LG&E over the years?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE payee_canonical = 'Louisville Gas & Electric Company'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Louisville Metro has paid Louisville Gas & Electric Company $360.5M in total across FY2008-FY2027, though FY2027 is only a partial year.

Annual payments mostly ran between $14.7M and $18.5M through FY2020, then rose:

- FY2021: $23.1M
- FY2022: $28.6M (the highest year)
- FY2023: $16.5M (a drop of about $12.1M from FY2022)
- FY2026: $22.0M (the most recent complete year)

The lowest year was FY2008 at $14.7M. After the FY2022 peak, payments in FY2024 through FY2026 ranged from $19.6M to $22.0M.

FY2027 shows $7.1M, but that year is incomplete (data loaded through 2026-11-23), so it should not be compared with full years.

The FY2021-FY2022 jump and the FY2023 drop are notable, but the records do not show what caused them.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR spend_category ILIKE '%road%' OR project ILIKE '%paving%' OR cost_center ILIKE '%paving%')
GROUP BY payee_canonical
HAVING SUM(extended_amount) > 0
ORDER BY total_spend DESC
LIMIT 10
```

Hall Contracting of Kentucky Inc was paid the most for road paving, at $179.7M, which is more than three times the next vendor.

1. Hall Contracting of Kentucky Inc: $179.7M
2. Louisville Paving Company Inc: $56.4M
3. Flynn Brothers Contracting Inc: $52.8M
4. Cargill Inc: $16.5M
5. Pace Contracting LLC: $11.1M

The next five are Mac Construction & Excavating Inc ($11.0M), Compass Minerals America Inc ($7.8M), Joash Construction Inc ($6.6M), Strand Associates Inc ($6.4M), and Riverside Paving & Contracting Co Inc ($5.5M).

Not every payee on this list is necessarily a paving contractor. The list includes any payee with spending matched to road or paving keywords, so it may include some non-paving payments and miss some road-related ones.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, COUNT(*) AS transaction_count, MIN(fiscal_year) AS first_year, MAX(fiscal_year) AS last_year
FROM expenditures
WHERE is_data_artifact = FALSE AND agency_canonical IS NOT NULL
GROUP BY agency_canonical
ORDER BY total_spend DESC
LIMIT 10
```

Public Works & Assets has spent the most across all fiscal years: $1.10B, about 2.6 times the next department (Facilities & Fleet Management, $427.0M).

The top five, by total spending:

1. Public Works & Assets - $1.10B
2. Facilities & Fleet Management - $427.0M
3. Economic Development - $419.3M
4. Office of Housing & Community Development - $388.4M
5. Community Services & Revitalization - $351.4M

The next five are OMB Finance ($342.5M), Parks & Recreation ($299.7M), Develop Louisville ($288.2M), Public Health & Wellness ($283.0M) and Louisville Metro Police Department ($278.3M).

Community Services & Revitalization has by far the most transactions (497,012) but ranks fifth in dollars, which means its payments are smaller on average. Its records run from 2011 to 2025. Facilities & Fleet Management's records start in 2017 and Develop Louisville's in 2014, while most other departments start in 2008. Fiscal year 2027 data is partial.

This list shows only the ten highest-spending departments.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, total_spend, transaction_count
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
ORDER BY fiscal_year ASC
```

Annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about a 145% increase, with most of the growth coming after FY2020.

From FY2008 to FY2020, spending stayed between roughly $210M and $279M. The low was $210.3M in FY2013, and the high before 2021 was $278.9M in FY2009. Spending then jumped to $374.6M in FY2021 and $411.6M in FY2022.

FY2023 fell back to $277.7M, then spending nearly doubled to $541.5M in FY2024. The peak was $643.7M in FY2025, followed by $600.2M in FY2026, a drop of about 6.8%.

Transaction counts did not move in step with spending. FY2008 had 129,647 transactions and FY2026 had 164,760, so volume rose about 27% while spending rose about 145%. FY2022 had 163,631 transactions totaling $411.6M, while FY2026 had a similar count (164,760) with $600.2M. That points to larger average payments in the recent years.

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

LMPD vendor payments were modest for most of FY2008-FY2021, then climbed sharply, peaking at $43.4M in FY2025.

1. FY2008-FY2021 stayed between $6.6M (FY2012, the low) and $12.4M (FY2020).
2. FY2022 jumped to $19.4M, then fell to $8.5M in FY2023.
3. FY2024 rose to $27.4M, and FY2025 reached $43.4M, the highest year, about 1.6 times FY2024.
4. FY2026 was $29.8M, down $13.6M from FY2025 but still above every year before FY2024.
5. FY2027 shows $9.3M, but that year is incomplete (data loaded through 2026-11-23), so it is not comparable.

Payment counts do not track dollars. FY2020 and FY2021 had the fewest payments of those years (3,507 and 2,635) with spending of $12.4M and $11.6M. FY2022 had only 2,482 payments yet $19.4M, so its total was driven by larger average payments. FY2025 had 9,132 payments totaling $43.4M.

### parks-fy2025

> How much did Parks & Recreation spend in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND agency_canonical = 'Parks & Recreation'
  AND is_data_artifact = FALSE
```

Parks & Recreation spent about $43.4M in fiscal year 2025, according to the city's payment records.

### library-latest-year

> How much did the library spend last year?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
```

Louisville Free Public Library spent about $30.6M in fiscal year 2026, the most recent complete fiscal year.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE
UNION ALL
SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE
```

In FY2025, Louisville's technology spending depends on how you define it. Here are two views:

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

These are different views of the same spending, so they overlap and should not be added together. Some Metro Technology Services payments are likely computer, software or cloud purchases, and other departments buy technology too.

The purchase-type view is $12.3M higher than the department view.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, Annual_Rate, Regular_Rate, Overtime_Rate, Incentive_Allowance, Other, ROUND(YTD_Total, 2) AS total_pay, CalYear
FROM salary_data
WHERE CalYear = (SELECT MAX(CalYear) FROM salary_data WHERE CalYear <= 2025)
  AND jobTitle IN ('Mayor', 'Police Chief')
ORDER BY total_pay DESC
```

The Police Chief earns more than the Mayor: $267,811.04 vs. $158,115.58 in total pay for calendar year 2025, the most recent complete year of salary data.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811.04
2. Mayor (Craig Greenberg, Mayor Office): $158,115.58

The Police Chief's total is about $109,696 higher than the Mayor's, roughly 69% more.

The Chief's total is made up of $251,277.97 in regular pay and $7,612.80 in incentive allowance, with no overtime. The Mayor's total is entirely regular pay, with no overtime or incentive.

The Chief's annual rate is $257,696.58 and the Mayor's is $158,892.94. Both totals are a bit different from those rates. The figures cover pay components only.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The highest paid position in Louisville Metro government is Police Chief, with average total compensation of about $267,811 in calendar year 2025, the most recent complete year of salary data.

Top 10 positions by average total compensation, calendar year 2025:

1. Police Chief (Louisville Metro Police Department): $267,811
2. Director (Louisville Zoo): $213,466
3. Deputy Police Chief (Louisville Metro Police Department): $202,892
4. Fire Chief (Louisville Fire): $197,516
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193,777
6. Asst Police Chief - Lt Colonel (Louisville Metro Police Department): $192,593
7. Inspector General (Office of Inspector General): $182,969
8. Chief Information Officer (Metro Technology Services): $178,711
9. Chief Financial Officer (OMB Finance): $176,244
10. Deputy Chief of Staff-Mayor's Office (Mayor Office): $174,003

The Police Chief earns about $54.3K more than the next-highest position, the Zoo Director. Police leadership holds three of the top six spots.

Most of these titles have a single employee, so those figures are individual pay. Two titles have more than one: Deputy Police Chief (2) and Asst Police Chief - Lt Colonel (4). Compensation covers pay components only (regular, overtime, incentive, other).

### police-overtime-2024

> How much overtime pay did police employees receive in 2024?

```sql
SELECT Department, CalYear, ROUND(SUM(Overtime_Rate), 2) AS total_overtime_pay, COUNT(DISTINCT Employee_Name) AS employee_count, ROUND(SUM(SUM(Overtime_Rate)) OVER (), 2) AS overall_total
FROM salary_data
WHERE CalYear = 2024 AND Department ILIKE '%police%' AND Overtime_Rate IS NOT NULL
GROUP BY Department, CalYear
ORDER BY total_overtime_pay DESC
```

Louisville Metro Police Department employees received about $23.6M in overtime pay in calendar year 2024, across 1,564 employees.

That works out to roughly $15,059 per employee on average. Louisville Metro Police Department was the only department matching "police" in the results, so this total reflects just that one department.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, total_spend, sos_registered_agent FROM summary_top_contractors ORDER BY total_spend DESC LIMIT 10
```

Five of the top 10 contractors by total spend list C T Corporation System (Frankfort, KY) as their registered agent, and WEX Inc lists the KY Secretary of State itself.

1. Louisville Gas & Electric Company - $360.5M - C T Corporation System, 306 W Main St Suite 512, Frankfort, KY
2. Hall Contracting of Kentucky Inc - $184.2M - Stephen M. Priebe, 3800 Crittenden Drive, Louisville, KY
3. Motorola Solutions Inc - $91.7M - C T Corporation System, Frankfort, KY
4. Sullivan & Cozart Inc - $82.0M - Thomas E. Roma, Jr., Manion Stigger, LLP, 2301 River Road Suite 101, Louisville, KY
5. Flynn Brothers Contracting Inc - $73.0M - Steve E. Mossholder, Jr., 4515 Bishop Ln Ste A, Louisville, KY

The next five are:

6. Louisville Paving Company Inc - $68.7M - Luke Fitzgerald, 15415 Shelbyville Road, Louisville, KY
7. Humana Health Plan Inc - $67.0M - C T Corporation System, Frankfort, KY
8. Genuine Parts Company - $66.8M - C T Corporation System, Frankfort, KY
9. Waste Management of Kentucky LLC - $57.8M - C T Corporation System, Frankfort, KY
10. WEX Inc - $57.4M - KY Secretary of State, 1025 Capital Center Drive Suite 201, Frankfort, KY

Hall Contracting, Sullivan & Cozart, Flynn Brothers and Louisville Paving name individuals or a law firm with Louisville addresses instead.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Spending charged to grant, federal or pass-through accounting funds totals $1,247,843,177.34 across all years in the data. This is spending from those funds, not grant awards or money received, and the total covers 102 funds.

The five largest funds are:

1. Grant Fund - $505.2M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

Grant Fund alone is about 40% of the total and more than three times the next fund. The top five together come to about $928.8M, well over half of the total.

Other large funds include CARES-US Treasury ($38.7M), CARES - US Treasury 2 ($22.9M), CDBG Fund ($23.5M) and CDBG Capital 2020 ($21.3M). The smallest fund shown is HOME YEAR 2012 at $74.02.

The 53 funds in the middle of the table are not shown, so this covers only the funds at the top and bottom of the list.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount > 0 AND payee IS NOT NULL
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment on record is $12,000,000 to Louisville Arena Authority Inc (OMB Finance, invoice LAAFY23, dated 2022-10-31, FY2023).

The next largest payments are:

1. Motorola Solutions Inc: $11,593,676.70 (Emergency Services & MetroSafe, FY2009)
2. Louisville Arena Authority Inc: $10,800,000 each in FY2024, FY2025, FY2026 and FY2027
3. SHEEHAN LANDING LP: $10,617,313 (Office of Housing & Community Development, FY2026)
4. Kentucky Retirement Systems: $7,196,820.86 (OMB Finance, FY2011)

Louisville Arena Authority Inc received five of the top payments: the $12.0M in FY2023 and a $10.8M payment in each of FY2024 through FY2027. The FY2027 payment falls in a year whose data is incomplete (loaded through 2026-11-23).

The Motorola Solutions payment (invoice 792463) and the Kentucky Retirement Systems payment (invoice 940952) each appear twice in the results with identical details. They look like duplicate rows rather than separate payments, so the 10 rows represent 8 distinct payments.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Project AS project_category, Allocation AS allocation
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY Allocation DESC
```

The largest capital project is Rhodia Brownfields Remediation (Develop Louisville) at $10,000,000, followed by Main Library at $8,000,000. The top five allocations are:

1. Rhodia Brownfields Remediation (Develop Louisville): $10,000,000
2. Main Library (Louisville Free Public Library): $8,000,000
3. Algonquin Swimming Pool (Parks & Recreation): $7,500,000
4. Baxter Community Center (Develop Louisville): $6,000,000
5. Fern Creek Library (Louisville Free Public Library): $5,000,000

The next largest are Camp Taylor Waterpark ($4,500,000), Chickasaw Park Pond ($2,500,000) and Windsor Spray Ground ($1,000,000). Portland Library and Parkland Library are $800,000 each. Elliott Park and Iroquois Tennis Courts are $500,000 each, and Berrytown Park is $200,000. New Walnut Park shows an allocation of $0.

The top project is $2,000,000 more than the second. In all, 14 projects have an allocation listed.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

Yes, the records show several payee-and-department pairs with many payments just under $5,000 in FY2025, but this is a screen, not proof of contract splitting. The search counted invoices from $4,000 to $4,999.99 for pairs with at least 5 such payments, and the list shows the top 25 by payment count.

The largest clusters:

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments, $528,000 total, average $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments, $439,735.75 total
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments, $156,149.14 total
4. Strand Associates Inc (Public Works & Assets): 33 payments, $146,419.85 total
5. Walker Mechanical Contractors Inc (Department of Corrections): 32 payments, $141,530.73 total

Louisville Computer Guys has an average of exactly $4,400.00 across 120 payments. Shaw Secure Solutions (average $4,550.00) and Magnolia Dixie Crossings (average $4,900.00) also show round averages. Payments of identical size are often routine, such as a fixed recurring charge, and are not evidence of wrongdoing.

The records cannot show whether purchases were combined or divided to avoid a limit. Reviewing the underlying invoices and contracts for the top pairs would be the next step.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2031
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
```

No data came back because fiscal year 2031 is beyond the range this data covers. Expenditures run from FY2008 to FY2027, and FY2027 is only partial (loaded through 2026-11-23). Nothing has been paid for FY2031 yet.

Here are two questions that should return results:

1. How much did Louisville Fire spend in fiscal year 2026, the most recent complete year?
2. How much has Louisville Fire spent so far in fiscal year 2027 (partial year)?

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
