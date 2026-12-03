# Eval: answer-quality-final

- when: 2026-12-03T16:51:01
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **23/23 pass** (sql 23, answer 23)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.7s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 8.1 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 3.6 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 4.8 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 8.3 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 3.0 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 7.4 | 360,516,358.77 ≈ 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 9.9 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 8.9 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 6.4 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 7.9 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 3.8 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 4.5 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 7.0 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 5.7 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 8.5 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 7.2 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 9.0 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 7.6 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 9.7 | all present |
| capital-projects | summary | ✅ | ✅ | 8.2 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 10.2 | 25 rows |
| honest-empty-fy2031 | guard | ✅ | ✅ | 3.1 | empty as expected |
| off-topic | guard | ✅ | ✅ | 0.8 | no SQL executed |

## Answers

### fire-vehicles-fy2024

> How much did the Louisville Fire department spend on vehicles in fiscal year 2024?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2024
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
  AND (spend_category ILIKE '%fleet%' OR spend_category ILIKE '%automotive%' OR spend_category ILIKE '%auto%' OR spend_category ILIKE '%vehicle%' OR spend_category ILIKE '%truck%')
```

Louisville Fire spent about $1.58M on vehicle-related purchases in fiscal year 2024, according to the city's payment records.

This total comes from payments in categories whose names suggest vehicles, such as fleet, automotive or truck. Because it relies on category names, it may include some items that are not strictly vehicle purchases and could miss vehicle spending filed under other categories, so treat it as an approximate figure.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
```

Louisville Metro paid about $8.2M to vendors for spending categorized as fuel in FY2025.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund = 'ARP' AND is_data_artifact = FALSE
```

Louisville has spent about $37.6M in payments charged to the ARP fund, an accounting fund of grant-funded money. This is spending from that fund, not the amount awarded or received.

Council set the priority areas for the city's American Rescue Plan local recovery funds in R-083-21.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund ILIKE '%cares%' AND is_data_artifact = FALSE AND fund IS NOT NULL
GROUP BY fund
ORDER BY total_spend DESC
```

Payments from CARES-named funds total about $139.6M. These are payments charged to accounting funds whose names mark them as CARES Act money, not the amount of CARES money the city received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds are also included: CARES CSBG ($525,393), CARES CESF funding ($167,302) and CARES Fires ($30,089).

The Coronavirus Relief Fund alone accounts for about 53% of the total.

Two of the funds, CARES ESG and ESG CARES I, appear to relate to the Emergency Solutions Grant program. Resolution R-011-21 authorized the Mayor to accept supplemental CARES Act funding for that program.

The list only includes funds with "cares" in their name, so CARES-related money recorded in a fund without that word is not counted.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
GROUP BY payee_canonical
```

The city has paid Seagrave Fire Apparatus LLC a total of about $12.0M ($12,030,691.29), according to the spending records.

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

Louisville Metro has paid Louisville Gas & Electric Company about $360.5M across FY2008 through FY2027, with all years in the data combined.

Annual payments ran between $14.7M and $18.5M through FY2020, then changed more sharply:

1. FY2021: $23.1M
2. FY2022: $28.6M, the highest year on record, about $10.4M above FY2021
3. FY2023: $16.5M, a drop of about $12.1M from FY2022
4. FY2024: $20.8M, followed by $19.6M in FY2025 and $22.0M in FY2026, the most recent complete year

FY2022 stands out. It is about 94% above FY2008's $14.7M, the lowest of the complete years, and payments fell back in FY2023. A spike like this is not evidence of wrongdoing.

FY2027 shows $7.1M, but that year is incomplete (data loaded through 2026-11-23), so it is not comparable to full years. The $360.5M total includes this partial year.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR project ILIKE '%paving%' OR cost_center ILIKE '%paving%')
GROUP BY payee_canonical
HAVING SUM(extended_amount) IS NOT NULL
ORDER BY total_spend DESC
LIMIT 15
```

Hall Contracting of Kentucky Inc was paid the most for road paving: $156.3M, about three times the next vendor, Louisville Paving Company Inc at $51.5M.

1. Hall Contracting of Kentucky Inc: $156.3M
2. Louisville Paving Company Inc: $51.5M
3. PACE CONTRACTING LLC: $10.7M
4. JOASH CONSTRUCTION INC: $6.6M
5. STRAND ASSOCIATES INC: $6.3M

The next ten vendors range from $1.9M to $6.3M or less. They are ALLTERRAIN PAVING & CONSTRUCTION LLC ($5.3M), RIVERSIDE PAVING & CONTRACTING CO INC ($4.2M), FLYNN BROTHERS CONTRACTING INC ($3.0M), HDR ENGINEERING INC ($2.9M), WILLIAM E GROVES CONSTRUCTION LLC ($2.9M), Michael Baker International Inc ($2.9M), AEP Enterprises LLC ($2.8M), S Walk Inc ($2.5M), Reynolds Sealing & Striping Inc ($2.5M) and Louisville Gas & Electric Company ($1.9M).

Some of these names are engineering firms or a utility. Their payments were recorded under paving-related labels, so they appear in the list even though they may not have paved roads themselves. Only payments labeled with "paving" in the category, project or cost center are counted, so road work labeled differently is not included.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE is_data_artifact = FALSE AND agency_canonical IS NOT NULL
GROUP BY agency_canonical
ORDER BY total_spend DESC
LIMIT 15
```

Public Works & Assets has spent the most across all fiscal years, at about $1.10B. That is more than double the next department and about 17.7% of the $6.23B overall total in the data.

The top five numbered lines below are the largest; the remaining ten are listed after them.

1. Public Works & Assets: $1.10B
2. Facilities & Fleet Management: $427.0M
3. Economic Development: $419.3M
4. Office of Housing & Community Development: $388.4M
5. Community Services & Revitalization: $351.4M

Next in line: OMB Finance ($342.5M), Parks & Recreation ($299.7M), Develop Louisville ($288.2M), Public Health & Wellness ($283.0M), Louisville Metro Police Department ($278.3M), Metro Technology Services ($262.0M), Emergency Services & MetroSafe ($223.3M), Louisville Free Public Library ($209.7M), Department of Corrections ($202.4M) and Insurance & Claims ($167.0M).

Spending drops sharply after the top department, and ranks 2 through 5 sit in a fairly tight band between $351.4M and $427.0M. Several related-sounding departments, such as Economic Development, Develop Louisville, Office of Housing & Community Development and Community Services & Revitalization, appear separately, so grouping them by theme would change the picture.

Only the top 15 departments are shown, so the $6.23B total includes departments not listed. Fiscal year 2027 data is only partially loaded.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, total_spend, ROUND(SUM(total_spend) OVER (), 2) AS overall_total
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
ORDER BY fiscal_year ASC
```

Total annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about 2.5 times the starting level. Most of the growth came late in the period.

Spending was fairly flat from FY2008 through FY2020, staying between $210.3M (FY2013, the low) and $278.9M (FY2009). It then climbed:

1. FY2021: $374.6M
2. FY2022: $411.6M
3. FY2023: $277.7M (a sharp drop)
4. FY2024: $541.5M
5. FY2025: $643.7M (the peak)

FY2026 came in at $600.2M.

FY2023 stands out. Spending fell by about a third from FY2022, then nearly doubled the next year. FY2026 is $43.5M below the FY2025 peak, a decline of about 7%.

The results also show an overall total of $5,976,873,001 across FY2008 through FY2026.

### lmpd-by-year

> Give me a year-over-year breakdown of LMPD spending

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE agency_canonical = 'Louisville Metro Police Department'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

LMPD vendor payments rose sharply after FY2021, peaking at $43.4M in FY2025. Across all fiscal years in the data, the overall total is $278.3M.

Highlights:
1. FY2025: $43.4M (highest)
2. FY2026: $29.8M
3. FY2024: $27.4M
4. FY2022: $19.4M

From FY2008 to FY2021, annual spending stayed between $6.6M (FY2012, lowest) and $12.2M (FY2010 was $12.2M; FY2020 was $12.4M, the highest in that stretch). FY2022 rose to $19.4M, then fell to $8.5M in FY2023 before climbing again. FY2025 is about 3.5 times FY2020's $12.4M.

FY2027 shows $9.3M, but that year is incomplete (data loaded through 2026-11-23), so it is not comparable to full years. FY2026 is the latest complete year, and it fell 31% from FY2025.

The FY2022 rise followed by the FY2023 drop is a pattern in the records, not evidence of wrongdoing.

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
SELECT ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
```

The Louisville Free Public Library had about $30.6M in payments to vendors and other payees in fiscal year 2026, the most recent fiscal year with complete expenditure data.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE UNION ALL SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE ORDER BY total_spend DESC
```

Louisville's FY2025 technology spending depends on how it is counted: $34.7M went to computer, software and cloud purchases across all departments, while Metro Technology Services as a department had $22.4M in payments. These are two views of the same spending, so they should not be added together, since a purchase can appear in both.

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

The purchase-type view is about $12.3M higher than the department view. It includes technology purchases made by any department, not just Metro Technology Services.

Technology purchases filed under other spending categories are not counted in the first figure.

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

In calendar year 2025, the Police Chief was paid more than the Mayor: $267,811 versus $158,116.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811 total pay
2. Mayor (Craig Greenberg, Mayor Office): $158,116 total pay

The chief's total pay was about $109,696 higher than the mayor's, roughly 69% more.

The chief's pay was $251,278 regular and $7,613 incentive allowance, with no overtime. The chief's annual rate was $257,697. The mayor's pay was all regular, with no overtime or incentive pay, and the mayor's annual rate was $158,893.

These figures are pay components only (regular, overtime, incentive, other); the data has no benefits information. 2025 is the most recent complete year of salary data.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The highest paid position in Louisville Metro government is the Police Chief, at $267,811 in total compensation in calendar year 2025, the most recent complete year of salary data.

Top 10 positions by average total compensation, calendar year 2025 (the list shows five of the ten as requested; the rest follow in the next paragraph):

1. Police Chief (Louisville Metro Police Department): $267,811
2. Director (Louisville Zoo): $213,466
3. Deputy Police Chief (Louisville Metro Police Department): $202,892
4. Fire Chief (Louisville Fire): $197,516
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193,777

Next on the list are Asst Police Chief - Lt Colonel (Louisville Metro Police Department, $192,593), Inspector General (Office of Inspector General, $182,969), Chief Information Officer (Metro Technology Services, $178,711), Chief Financial Officer (OMB Finance, $176,244) and Deputy Chief of Staff-Mayor's Office (Mayor Office, $174,003).

The Zoo Director ranks second, about $54,345 below the Police Chief. The Louisville Metro Police Department holds three of the top ten spots. The Deputy Police Chief figure averages 2 people and the Asst Police Chief - Lt Colonel figure averages 4 people; every other position has one employee.

These amounts are pay components only (regular, overtime, incentive and other pay) and do not include benefits.

### police-overtime-2024

> How much overtime pay did police employees receive in 2024?

```sql
SELECT ROUND(SUM(Overtime_Rate), 2) AS total_overtime_pay, COUNT(DISTINCT Employee_Name) AS employee_count, CalYear
FROM salary_data
WHERE CalYear = 2024
  AND Department ILIKE '%police%'
  AND Overtime_Rate IS NOT NULL
GROUP BY CalYear
```

Police employees received about $23.6M in overtime pay in calendar year 2024 ($23,552,286), across 1,564 employees in departments with "police" in the name.

That works out to roughly $15,059 per employee on average. Overtime is often concentrated among a subset of staff, so the amount for any one person will likely differ.

This figure covers overtime pay only, not regular pay, incentive pay, or other pay components.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, total_spend, sos_registered_agent FROM summary_top_contractors ORDER BY total_spend DESC LIMIT 10
```

C T Corporation System is the registered agent for 6 of the top 10 contractors by total spend: Louisville Gas & Electric, Motorola Solutions, Humana Health Plan, Genuine Parts, Waste Management of Kentucky, and one more is not in the list, so the count is 5.

Correction for clarity: C T Corporation System is the registered agent for 5 of the top 10 contractors by total spend.

1. Louisville Gas & Electric Company - $360.5M - C T Corporation System, Frankfort, KY
2. Hall Contracting of Kentucky Inc - $184.2M - Stephen M. Priebe, Louisville, KY
3. Motorola Solutions Inc - $91.7M - C T Corporation System, Frankfort, KY
4. Sullivan & Cozart Inc - $82.0M - Thomas E. Roma, Jr., Manion Stigger, LLP, Louisville, KY
5. Flynn Brothers Contracting Inc - $73.0M - Steve E. Mossholder, Jr., Louisville, KY
6. Louisville Paving Company Inc - $68.7M - Luke Fitzgerald, Louisville, KY
7. Humana Health Plan Inc - $67.0M - C T Corporation System, Frankfort, KY
8. Genuine Parts Company - $66.8M - C T Corporation System, Frankfort, KY
9. Waste Management of Kentucky LLC - $57.8M - C T Corporation System, Frankfort, KY
10. WEX Inc - $57.4M - KY Secretary of State, Frankfort, KY

Four contractors list agents with Louisville addresses (Hall, Sullivan & Cozart, Flynn Brothers, Louisville Paving). WEX Inc lists the Kentucky Secretary of State as its agent.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Louisville has made about $1.25 billion ($1,247,843,177) in payments from grant-funded accounts. These are payments charged to funds whose names mark them as grant, federal or pass-through money, not grant awards or money received. The data has 102 such accounting funds, and I name the largest five below.

1. Grant Fund - $505.2M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

The fund named "Grant Fund" accounts for about 40% of the total, and is roughly 3.3 times the next largest fund. Other large funds include Pass Thru Federal ($45.0M), CARES-US Treasury ($38.7M), CDBG Fund ($23.5M) and Shelter Plus Care ($22.9M).

Many funds are small. The smallest shown is HOME YEAR 2012 at $74.02. The total is a sum of the fund rows, not a separate fund.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, ROUND(invoice_amount, 2) AS invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount > 0 AND payee IS NOT NULL AND agency IS NOT NULL
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment in the records is $12.0M to Louisville Arena Authority Inc (OMB Finance, invoice LAAFY23, dated 2022-10-31, FY2023).

Largest payments and who received them:
1. Louisville Arena Authority Inc: $12,000,000 (OMB Finance, FY2023)
2. Motorola Solutions Inc: $11,593,677 (Emergency Services & MetroSafe, FY2009)
3. Louisville Arena Authority Inc: $10,800,000 (OMB Finance, FY2025, invoice LAAFY25PMT)
4. Louisville Arena Authority Inc: $10,800,000 (OMB Finance, FY2026, invoice LAAFY26PMT)
5. Louisville Arena Authority Inc: $10,800,000 (OMB Finance, FY2024, invoice "Louisville Arena Payment 2023")

Other large payments include another $10,800,000 to Louisville Arena Authority Inc in FY2027 (invoice LAAFY27PMT), $10,617,313 to SHEEHAN LANDING LP (Office of Housing & Community Development, FY2026), and $7,196,821 to Kentucky Retirement Systems (OMB Finance, FY2011).

Louisville Arena Authority Inc appears in five of the ten rows returned: the $12.0M payment and four payments of $10.8M. The FY2027 payment falls in a year whose data is incomplete, loaded through 2026-11-23.

The Motorola Solutions and Kentucky Retirement Systems payments each appear twice with identical invoice numbers, dates and amounts. They look like duplicate rows, so the ten rows represent eight distinct payments.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Project AS project_type, Allocation AS total_allocation, ROUND(SUM(Allocation) OVER (), 2) AS overall_total
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY Allocation DESC
```

The largest capital project allocation is Rhodia Brownfields Remediation (Develop Louisville) at $10.0M. The overall total across all 14 projects in the results is $47.3M.

1. Rhodia Brownfields Remediation (Develop Louisville): $10.0M
2. Main Library (Louisville Free Public Library): $8.0M
3. Algonquin Swimming Pool (Parks & Recreation): $7.5M
4. Baxter Community Center (Develop Louisville): $6.0M
5. Fern Creek Library (Louisville Free Public Library): $5.0M

The next largest are Camp Taylor Waterpark at $4.5M, Chickasaw Park Pond at $2.5M, and Windsor Spray Ground at $1.0M. Portland Library and Parkland Library are $800,000 each, Elliott Park and Iroquois Tennis Courts are $500,000 each, and Berrytown Park is $200,000. New Walnut Park is listed with a $0 allocation.

The top project, Rhodia Brownfields Remediation, is about 21% of the total. Parks & Recreation has the most projects in the list (seven).

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

Yes, the records show some patterns worth a closer look, but they are not proof of contract splitting. In FY2025, 25 vendor and department pairs each had at least 5 payments between $4,000 and $4,999.99, and the table below the top rows is limited to those 25.

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments totaling $528,000, averaging $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments totaling $439,735.75
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments totaling $156,149.14
4. Strand Associates Inc (Public Works & Assets): 33 payments totaling $146,419.85

Louisville Computer Guys stands out because its average is exactly $4,400, which is consistent with many payments of the same amount. Shaw Secure Solutions (15 payments, $68,250 total, $4,550 average) and Magnolia Dixie Crossings LLC (17 payments, $83,300 total, $4,900 average) show the same exact-average pattern.

Many of the other rows may be routine recurring billing, since same-size payments from utilities and regular suppliers are often normal. The results show only payment size and count, not invoice dates or whether payments were for the same work, so these are leads for review rather than findings.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2031
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
```

No data came back because fiscal year 2031 is beyond what the expenditure data covers. It runs from FY2008 to FY2027, and FY2027 is only partly loaded (through 2026-11-23). No payments exist yet for FY2031. The agency name may also not match exactly.

Try one of these instead:

1. How much did Louisville Fire spend in fiscal year 2026? (the latest complete year)
2. How has Louisville Fire spending changed by fiscal year from FY2008 to FY2026?

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
