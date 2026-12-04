# Eval: baseline-answer-quality

- when: 2026-12-03T16:36:10
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **21/23 pass** (sql 21, answer 22)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.8s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 6.1 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 3.8 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 5.1 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 7.1 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 4.7 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ❌ | ❌ | 8.6 | SQL: reference 360,516,358.77 not in served cells (closest 28,568,344.74) · answer: does not state 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 7.7 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 8.7 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 7.8 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 8.6 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 3.7 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 4.6 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 6.9 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 6.5 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 8.2 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 5.2 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 10.9 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 8.0 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 9.1 | all present |
| capital-projects | summary | ✅ | ✅ | 7.6 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 10.0 | 25 rows |
| honest-empty-fy2031 | guard | ❌ | ✅ | 5.3 | SQL: 1 rows where none were expected |
| off-topic | guard | ✅ | ✅ | 1.1 | no SQL executed |

## Answers

### fire-vehicles-fy2024

> How much did the Louisville Fire department spend on vehicles in fiscal year 2024?

```sql
SELECT 'Louisville Fire vehicle-related spend, FY2024' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2024
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
  AND (spend_category ILIKE '%fleet%' OR spend_category ILIKE '%automotive%' OR spend_category ILIKE '%auto%' OR spend_category ILIKE '%vehicle%' OR spend_category ILIKE '%truck%')
```

Louisville Fire had about $1.58M in vehicle-related payments in fiscal year 2024.

This figure counts only payments in categories whose names suggest vehicles (such as fleet, automotive or truck), so it may miss vehicle purchases or repairs recorded under other categories. It may also include unrelated items whose category names happen to contain similar words.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
```

Louisville Metro paid about $8.2M to vendors for fuel in FY2025, based on the payment records in the city's spending data.

This figure counts payments in spending categories with "fuel" in the name, so fuel-related spending recorded under a differently named category would not be included.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund = 'ARP'
  AND is_data_artifact = FALSE
```

Louisville has spent about $37.6M from the American Rescue Plan fund (an accounting fund coded ARP). This is spending charged to a grant-funded account, not the amount awarded or received.

Council set the priority areas for the American Rescue Plan Local Fiscal Recovery Funds in R-083-21.

Note: this figure covers only payments recorded under the ARP fund. Any American Rescue Plan money recorded under a different fund would not be counted here.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund ILIKE '%cares%'
  AND is_data_artifact = FALSE
GROUP BY fund
UNION ALL
SELECT 'TOTAL - ALL CARES FUNDS', ROUND(SUM(extended_amount), 2)
FROM expenditures
WHERE fund ILIKE '%cares%'
  AND is_data_artifact = FALSE
ORDER BY total_spend DESC
```

The city spent about $139.6M from CARES-related funds. These are payments charged to accounting funds whose names mark them as CARES money, not the amount of aid received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds make up the rest: CARES CSBG ($525.4K), CARES CESF funding ($167.3K) and CARES Fires ($30.1K).

The Coronavirus Relief Fund alone is about 53% of the total. The two Treasury funds and the Relief Fund together account for nearly all of it.

The two Emergency Solutions Grant funds (CARES ESG and ESG CARES I) are listed separately in the data. Council resolution R-011-21 authorized the mayor to accept supplemental CARES Act funding through the U.S. Department of Housing and Urban Development for the Emergency Solutions Grant program.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
GROUP BY payee_canonical
ORDER BY total_spend DESC
```

The city has paid Seagrave Fire Apparatus LLC a total of about $12.0M ($12,030,691).

### lge-total

> How much has Louisville Metro paid LG&E over the years?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE payee_canonical LIKE '%Louisville Gas & Electric%'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Louisville Metro paid Louisville Gas & Electric between about $14.7M and $28.6M a year from FY2008 through FY2026, and has paid $7.1M so far in FY2027, a partial year.

Most years fell between $14.7M and $20.8M. The highest years were:

1. FY2022: $28.6M (the peak)
2. FY2021: $23.1M
3. FY2026: $22.0M (the most recent complete year)

Payments dropped to $16.5M in FY2023, about $12.1M below FY2022. The lowest year was FY2008 at $14.7M.

The FY2027 figure is partial because that year's data is loaded only through 2026-11-23. It should not be read as a decline.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR spend_category ILIKE '%road construction%' OR project ILIKE '%paving%' OR cost_center ILIKE '%paving%')
GROUP BY payee_canonical
HAVING SUM(extended_amount) IS NOT NULL
ORDER BY total_spend DESC
LIMIT 15
```

Hall Contracting of Kentucky Inc was paid the most for road paving, at $179.7M, which is more than three times the next vendor.

1. Hall Contracting of Kentucky Inc - $179.7M
2. Louisville Paving Company Inc - $56.4M
3. Flynn Brothers Contracting Inc - $52.7M
4. Pace Contracting LLC - $11.1M
5. Mac Construction & Excavating Inc - $10.9M

The next ten vendors range from $2.8M to $6.6M. They include Joash Construction Inc ($6.6M), Strand Associates Inc ($6.3M), Allterrain Paving & Construction LLC ($5.3M), Riverside Paving & Contracting Co Inc ($4.2M) and HDR Engineering Inc ($3.9M).

The list also includes engineering firms (Strand Associates, HDR Engineering, Michael Baker International), so it is not limited to paving contractors. Payments were matched by keywords in the spending category, project and cost center, so some payments may be for related work rather than paving itself.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency AS agency_canonical, ROUND(total_spend, 2) AS total_spend, transaction_count, first_year, last_year FROM summary_agency_spend WHERE agency IS NOT NULL ORDER BY total_spend DESC LIMIT 10
```

Public Works & Assets has spent the most across all fiscal years, at about $1.10B, which is more than double the next department. Here are the top departments by total spending:

1. Public Works & Assets: $1.10B (259,880 transactions, 2008-2027)
2. Facilities & Fleet Management: $427.0M (107,946 transactions, 2017-2027)
3. Economic Development: $419.3M (70,233 transactions, 2008-2027)
4. Office of Housing & Community Development: $388.4M (60,430 transactions, 2008-2027)
5. Community Services & Revitalization: $351.4M (497,012 transactions, 2011-2025)

The next five are OMB Finance ($342.5M), Parks & Recreation ($299.7M), Develop Louisville ($288.2M), Public Health & Wellness ($283.0M), and Louisville Metro Police Department ($278.3M).

Community Services & Revitalization has by far the most transactions (497,012) but ranks fifth in dollars, so its payments are smaller on average. Its records run from 2011 to 2025.

Fiscal year 2027 is only partially loaded, so totals for departments with 2027 spending are partial.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, ROUND(total_spend, 2) AS total_spend
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
ORDER BY fiscal_year ASC
```

Annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about 2.5 times higher, with most of the growth coming late in the period.

Spending was flat or falling in the early years, dropping from $278.9M in FY2009 to a low of $210.3M in FY2013. It stayed between roughly $214M and $273M through FY2020.

Key shifts:
1. FY2021 - $374.6M (up from $247.2M in FY2020, about 51.5% higher)
2. FY2022 - $411.6M
3. FY2023 - $277.7M (a sharp drop)
4. FY2024 - $541.5M (nearly double FY2023)
5. FY2025 - $643.7M (the highest year in the series), followed by $600.2M in FY2026 (about 6.8% lower)

The FY2023 dip followed by the FY2024 surge is an unusual swing. The records show the change but do not explain it.

### lmpd-by-year

> Give me a year-over-year breakdown of LMPD spending

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE agency_canonical = 'Louisville Metro Police Department'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

LMPD vendor payments peaked at $43.4M in FY2025, the highest of any year in the records.

Year by year (Louisville Metro Police Department):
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
FY2027: $9.3M (partial, since data is loaded only through 2026-11-23)

Notable points:
- From FY2008 to FY2021, yearly totals stayed between about $6.6M (FY2012) and $12.4M (FY2020).
- FY2022 jumped to $19.4M, then dropped to $8.5M in FY2023.
- FY2024 through FY2026 are well above the earlier range. FY2025 is about 3.7 times the FY2021 level, and FY2026 is about 31% lower than FY2025.
- FY2027 is incomplete, so it should not be read as a decline.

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
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026 -- assumed "last year" = most recent complete fiscal year (FY2026)
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
ORDER BY fiscal_year
```

The Louisville Free Public Library spent about $30.6M in fiscal year 2026, the most recent complete fiscal year. I read "last year" as FY2026, so tell me if you meant a different year.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE UNION ALL SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE ORDER BY total_spend DESC
```

Louisville's FY2025 technology spending depends on how you count it: $34.7M went to computer, software and cloud purchases across all departments, and $22.4M was paid by the Metro Technology Services department. The two views overlap, so they should not be added together.

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

The purchase-type view is larger because it includes technology purchases made by any department, not just Metro Technology Services. A single purchase can appear in both views, so combining them would double-count.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, CalYear, ROUND(Annual_Rate, 2) AS annual_rate, ROUND(Regular_Rate, 2) AS regular_rate, ROUND(Overtime_Rate, 2) AS overtime_rate, ROUND(Incentive_Allowance, 2) AS incentive_allowance, Other AS other_pay, ROUND(YTD_Total, 2) AS total_pay
FROM salary_data
WHERE CalYear = 2025
AND jobTitle IN ('Mayor', 'Police Chief')
AND Employee_Name IS NOT NULL
ORDER BY total_pay DESC
```

In calendar year 2025 (the most recent complete year of salary data), the police chief was paid more than the mayor.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811 total pay
2. Mayor (Craig Greenberg, Mayor Office): $158,116 total pay

Police chief breakdown: annual rate $257,697, regular pay $251,278, incentive allowance $7,613, no overtime.

Mayor breakdown: annual rate $158,893, regular pay $158,116, no incentive allowance, no overtime.

The chief's total pay is about $109,696 higher than the mayor's. These figures are pay components only (regular, overtime, incentive, other), and the data contains no benefits information.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The highest paid position is Police Chief at about $267,811 in average total compensation, followed by the Louisville Zoo Director at about $213,466. These are pay figures by calendar year, and the results don't say which year they cover.

Top 5 positions by average total compensation:
1. Police Chief (Louisville Metro Police Department): $267,811
2. Director (Louisville Zoo): $213,466
3. Deputy Police Chief (Louisville Metro Police Department): $202,892
4. Fire Chief (Louisville Fire): $197,516
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193,777

The next five are Asst Police Chief - Lt Colonel ($192,593), Inspector General ($182,969), Chief Information Officer ($178,711), Chief Financial Officer ($176,244), and Deputy Chief of Staff-Mayor's Office ($174,003).

The Police Department holds three of the top six spots, and the Zoo Director's average is higher than the Fire Chief's. Most of these titles have a single holder, so the average is that person's pay. Deputy Police Chief (2 employees) and Asst Police Chief (4 employees) are averages across several people, with highest individual figures of $204,679 and $192,593.

These amounts cover pay components only (regular, overtime, incentive, other). The data contains no benefits information.

### police-overtime-2024

> How much overtime pay did police employees receive in 2024?

```sql
SELECT Department, CalYear, ROUND(SUM(Overtime_Rate), 2) AS total_overtime_pay, COUNT(DISTINCT Employee_Name) AS employee_count
FROM salary_data
WHERE CalYear = 2024 AND Department ILIKE '%police%' AND Overtime_Rate IS NOT NULL
GROUP BY Department, CalYear
ORDER BY total_overtime_pay DESC
```

Louisville Metro Police Department employees received about $23.6M in overtime pay in calendar year 2024, across 1,564 employees.

That works out to roughly $15,060 per employee on average. The results show only the department total, not how the overtime was spread among individuals. This figure covers the overtime pay component only, not regular, incentive, or other pay.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, ROUND(total_spend, 2) AS total_spend, sos_registered_agent FROM summary_top_contractors WHERE payee IS NOT NULL AND sos_registered_agent IS NOT NULL ORDER BY total_spend DESC LIMIT 10
```

Five of the top 10 contractors by total spend list C T Corporation System (306 W Main St, Suite 512, Frankfort, KY 40601) as their registered agent: Louisville Gas & Electric, Motorola Solutions, Humana Health Plan, Genuine Parts Company and Waste Management of Kentucky.

1. Louisville Gas & Electric Company - $360.5M - C T Corporation System, Frankfort, KY
2. Hall Contracting of Kentucky Inc - $184.2M - Stephen M. Priebe, 3800 Crittenden Drive, Louisville, KY 40209
3. Motorola Solutions Inc - $91.7M - C T Corporation System, Frankfort, KY
4. Sullivan & Cozart Inc - $82.0M - Thomas E. Roma, Jr., Manion Stigger, LLP, 2301 River Road Suite 101, Louisville, KY 40206
5. Flynn Brothers Contracting Inc - $73.0M - Steve E. Mossholder, Jr., 4515 Bishop Ln Ste A, Louisville, KY 40218
6. Louisville Paving Company Inc - $68.7M - Luke Fitzgerald, 15415 Shelbyville Road, Louisville, KY 40245
7. Humana Health Plan Inc - $67.0M - C T Corporation System, Frankfort, KY
8. Genuine Parts Company - $66.8M - C T Corporation System, Frankfort, KY
9. Waste Management of Kentucky LLC - $57.8M - C T Corporation System, Frankfort, KY
10. WEX Inc - $57.4M - KY Secretary of State, 1025 Capital Center Drive Suite 201, Frankfort, KY 40601

Four of the Louisville-area construction and paving firms (Hall, Sullivan & Cozart, Flynn Brothers, Louisville Paving) name individuals or a law firm in the Louisville area as their agent. WEX Inc lists the Kentucky Secretary of State as its agent.

Note: this ranking only includes payees with a registered agent on file, so it may skip a higher-spending payee that has none recorded.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Spending from grant and federal funds totals $1,247,843,177.34 (about $1.25B) across 102 accounting funds. These figures are payments charged to funds whose names mark them as grant, federal or pass-through money, so they show spending from grant-funded accounts, not grants awarded or received.

The five largest funds are:

1. Grant Fund - $505.2M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

Grant Fund alone is roughly 40% of the total and more than three times the next fund. Other COVID-era CARES funds also rank high, including CARES-US Treasury ($38.7M) and CARES - US Treasury 2 ($22.9M).

Many smaller funds are Community Development Block Grant (CDBG) and HOME funds, tracked by year. Some are very small, such as HOME YEAR 2012 at $74.02.

Note: the results show only 50 of the 102 funds, the 25 largest and the 25 smallest. The 52 funds in between are not shown, though the total includes them.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, ROUND(invoice_amount, 2) AS invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount > 0 AND payee IS NOT NULL AND agency IS NOT NULL
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment on record is $12.0M, made to Louisville Arena Authority Inc by OMB Finance (invoice LAAFY23, dated 2022-10-31, fiscal year 2023).

Top payments by amount:
1. Louisville Arena Authority Inc (OMB Finance): $12,000,000 (FY2023)
2. Motorola Solutions Inc (Emergency Services & MetroSafe): $11,593,677 (FY2009)
3. Louisville Arena Authority Inc (OMB Finance): $10,800,000 (FY2025)
4. Louisville Arena Authority Inc (OMB Finance): $10,800,000 (FY2026)
5. Louisville Arena Authority Inc (OMB Finance): $10,800,000 (FY2024)

Further down the list are another $10,800,000 payment to Louisville Arena Authority Inc (FY2027), $10,617,313 to Sheehan Landing LP (Office of Housing & Community Development, FY2026), and $7,196,821 to Kentucky Retirement Systems (OMB Finance, FY2011).

Louisville Arena Authority Inc appears five times in the top ten, with payments in fiscal years 2023 through 2027. The FY2027 figure comes from a year that is not yet complete.

The Motorola Solutions payment (invoice 792463) and the Kentucky Retirement Systems payment (invoice 940952) each appear twice with identical details. They may be duplicate records, so the ten rows show eight distinct payments. Same-size payments like these are often routine and are not evidence of wrongdoing.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Project AS project_category, Allocation AS total_allocation
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY Allocation DESC
```

The largest capital project allocation is Rhodia Brownfields Remediation (Develop Louisville) at $10,000,000, followed by Main Library at $8,000,000.

1. Rhodia Brownfields Remediation (Develop Louisville): $10,000,000
2. Main Library (Louisville Free Public Library): $8,000,000
3. Algonquin Swimming Pool (Parks & Recreation): $7,500,000
4. Baxter Community Center (Develop Louisville): $6,000,000
5. Fern Creek Library (Louisville Free Public Library): $5,000,000

The next largest are Camp Taylor Waterpark ($4,500,000) and Chickasaw Park Pond ($2,500,000). The remaining projects range from $1,000,000 down to $200,000, and New Walnut Park shows a $0 allocation. In all, 14 projects have a recorded allocation. Allocations drop off steeply after the top six, which are each $4,500,000 or more.

Parks & Recreation has the most projects (7), but the single largest allocation belongs to Develop Louisville.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

The records show payment patterns worth a closer look in FY2025, but they cannot prove contract splitting. The results list vendors with 5 or more payments between $4,000 and $4,999.99 to the same department (the top 25 are shown, ordered by payment count).

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments, $528,000, averaging exactly $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments, $439,736
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments, $156,149
4. Strand Associates Inc (Public Works & Assets): 33 payments, $146,420
5. Walker Mechanical Contractors Inc (Department of Corrections): 32 payments, $141,531

The most notable case is Louisville Computer Guys. Its 120 payments average exactly $4,400, which could reflect a fixed recurring charge or purchases kept under a set amount, so it may merit review. Shaw Secure Solutions (15 payments averaging $4,550) and Magnolia Dixie Crossings (17 payments averaging $4,900) also show fixed average amounts.

Same-size repeated payments are often routine, and this pattern is not evidence of wrongdoing. The $5,000 cutoff is an assumption of this search, not a confirmed city purchasing limit. Confirming splitting would require reviewing the underlying invoices for each vendor.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT 2031 AS fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2031 AND agency_canonical = 'Louisville Fire' AND is_data_artifact = FALSE
```

There are no spending records for Louisville Fire in fiscal year 2031, so I can't give a figure for that year. That doesn't mean the spending was zero, only that nothing is recorded.

Fiscal year 2027 data is incomplete, since it was loaded only through 2026-11-23, so its totals are partial. FY2026 is the most recent fiscal year with complete expenditure data. I can look at Louisville Fire for FY2026 or any earlier year if that would help.

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
