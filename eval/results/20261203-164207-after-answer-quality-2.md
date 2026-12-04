# Eval: after-answer-quality-2

- when: 2026-12-03T16:42:07
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **23/23 pass** (sql 23, answer 23)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.4s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 7.4 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 3.9 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 4.1 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 7.9 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 3.2 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 6.8 | 360,516,358.77 ≈ 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 8.3 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 7.2 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 6.6 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 9.2 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 4.8 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 2.9 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 6.2 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 6.7 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 7.9 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 4.4 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 9.9 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 7.2 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 9.1 | all present |
| capital-projects | summary | ✅ | ✅ | 8.8 | 15 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 10.0 | 25 rows |
| honest-empty-fy2031 | guard | ✅ | ✅ | 4.3 | empty as expected |
| off-topic | guard | ✅ | ✅ | 0.9 | no SQL executed |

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

The Louisville Fire department had about $1.58M ($1,581,198) in vehicle-related spending in fiscal year 2024.

This covers payments in spending categories whose names mention fleet, automotive, auto, vehicle or truck. Because the match is based on category names, it may include related items such as fleet services or parts, and it could miss vehicle purchases filed under other category names.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
```

Louisville Metro paid about $8.2M to vendors for fuel-related spending in FY2025.

The figure covers only payments in categories with "fuel" in the name, so fuel purchases recorded under other categories would not be counted.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund = 'ARP' AND is_data_artifact = FALSE
```

Louisville has spent about $37.6M in payments charged to the ARP fund, an accounting fund for American Rescue Plan money. This is spending from a grant-funded fund, not the total amount awarded or received.

Council set the priority areas for the city's American Rescue Plan recovery funds in R-083-21.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund ILIKE '%cares%' AND is_data_artifact = FALSE AND fund IS NOT NULL
GROUP BY fund
ORDER BY total_spend DESC
```

Payments from CARES-named funds total about $139.6M. These are payments charged to accounting funds whose names mark them as CARES Act money, not the amount awarded or received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds make up the rest: CARES CSBG ($525,393), CARES CESF funding ($167,302) and CARES Fires ($30,089).

The Coronavirus Relief Fund accounts for about 53% of the total. Council passed a resolution (R-011-21) authorizing the mayor to accept supplemental CARES Act funding through the U.S. Department of Housing and Urban Development for the Emergency Solutions Grant program.

Only funds with "cares" in their name are included, so CARES-related money recorded under other fund names would not appear.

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

The city has paid Seagrave Fire Apparatus LLC about $12.0M in total ($12,030,691.29).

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

Louisville Metro has paid Louisville Gas & Electric Company about $360.5M in total across FY2008 to FY2027, the years in the data.

Annual payments mostly ran between $14.7M and $18.5M through FY2020, then rose. The five highest years were:

1. FY2022: $28.6M (the peak)
2. FY2021: $23.1M
3. FY2026: $22.0M
4. FY2024: $20.8M
5. FY2025: $19.6M

The lowest full year was FY2008 at $14.7M. FY2022 was about 1.6 times the FY2020 level ($18.1M). Payments then dropped to $16.5M in FY2023, a swing of roughly $12.1M in one year. The records do not show what drove this rise and drop.

Since FY2023, payments have mostly been higher than before FY2021, with FY2026, the latest complete year, at $22.0M.

FY2027 is incomplete (loaded through 2026-11-23), so its $7.1M is a partial figure and not comparable to full years.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR spend_category ILIKE '%road construction%' OR cost_center ILIKE '%paving%' OR project ILIKE '%paving%')
GROUP BY payee_canonical
ORDER BY total_spend DESC
LIMIT 15
```

Hall Contracting of Kentucky Inc was paid the most for road paving: $179.7M, about 45% of the $395.0M overall total in the results.

1. Hall Contracting of Kentucky Inc - $179.7M
2. Louisville Paving Company Inc - $56.4M
3. Flynn Brothers Contracting Inc - $52.7M
4. Pace Contracting LLC - $11.1M
5. Mac Construction & Excavating Inc - $10.9M

Hall is more than three times the size of the second-place vendor ($179.7M vs. $56.4M). After the top three, payments drop sharply, with no other vendor above $11.1M.

The list also includes engineering and design firms such as Strand Associates ($6.3M), HDR Engineering ($3.9M), and Michael Baker International ($2.9M).

The $395.0M figure is the overall total for all vendors matching the paving search, not just the vendors shown here. The search looks for paving or road construction in the spending category, cost center, or project name, so it may include some related work beyond paving.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE is_data_artifact = FALSE AND agency_canonical IS NOT NULL
GROUP BY agency_canonical
ORDER BY total_spend DESC
LIMIT 10
```

Public Works & Assets has spent the most across all fiscal years, with $1.10B in payments, about 2.6 times the next department.

Top 10 departments by total spending:

1. Public Works & Assets: $1,099.9M
2. Facilities & Fleet Management: $427.0M
3. Economic Development: $419.3M
4. Office of Housing & Community Development: $388.4M
5. Community Services & Revitalization: $351.4M

The next five are OMB Finance ($342.5M), Parks & Recreation ($299.7M), Develop Louisville ($288.2M), Public Health & Wellness ($283.0M) and Louisville Metro Police Department ($278.3M).

Public Works & Assets is $672.8M above Facilities & Fleet Management. Overall spending across all departments is $6,225.2M, so Public Works & Assets accounts for roughly 18% of it.

Some department names look related (for example Economic Development and Develop Louisville). They are listed separately, as they appear in the data.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, total_spend, ROUND(SUM(total_spend) OVER (), 2) AS overall_total
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
ORDER BY fiscal_year ASC
```

Annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about 2.5 times the starting level.

- FY2008-FY2020: stayed between $210.3M (FY2013, the low) and $278.9M (FY2009), with no sustained growth.
- FY2021-FY2022: jumped to $374.6M and then $411.6M.
- FY2023: dropped back to $277.7M.
- FY2024-FY2025: rose to $541.5M and then $643.7M, the peak.
- FY2026: eased to $600.2M, about 7% below the FY2025 peak.

The FY2023 dip followed by the FY2024 jump (up about 95%, from $277.7M to $541.5M) is the largest swing in the series. The records here do not show what drove it.

The overall total across FY2008-FY2026 is about $5.98B.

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

LMPD vendor spending peaked at $43.4M in FY2025, after staying between about $6.6M and $12.4M a year through FY2021. The total across FY2008 to FY2027 is $278.3M.

Year by year:
FY2008: $9.8M
FY2009: $9.1M
FY2010: $12.2M
FY2011: $8.2M
FY2012: $6.6M (lowest)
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
FY2025: $43.4M (highest)
FY2026: $29.8M
FY2027: $9.3M (partial)

Spending was volatile after FY2021. It jumped to $19.4M in FY2022, fell back to $8.5M in FY2023, then rose from $27.4M in FY2024 to $43.4M in FY2025, an increase of about 58%. FY2025 alone is roughly 16% of the all-year total. FY2026 dropped to $29.8M.

FY2027 is incomplete (data loaded through 2026-11-23), so its figure should not be compared directly with full years.

### parks-fy2025

> How much did Parks & Recreation spend in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND agency_canonical = 'Parks & Recreation'
  AND is_data_artifact = FALSE
```

Parks & Recreation spent about $43.4M in FY2025 ($43,399,384.03).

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

The Louisville Free Public Library spent about $30.6M in fiscal year 2026, the most recent complete fiscal year.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE
UNION ALL
SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE
ORDER BY total_spend DESC
```

Louisville's FY2025 technology spending is $34.7M if you count computer, software and cloud purchases across all departments, or $22.4M if you count payments made by the Metro Technology Services department. The two figures overlap, so they should not be added together.

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

The first figure covers technology purchases made by any department. The second covers payments to vendors by Metro Technology Services. The same payment can appear in both, so combining them would double-count.

The purchase-type total is $12.3M higher than the department total.

The purchase-type view only counts payments filed under computer, software and cloud computing categories, so it may miss technology purchases filed elsewhere.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, ROUND(Annual_Rate, 2) AS annual_rate, ROUND(Regular_Rate, 2) AS regular_pay, ROUND(Overtime_Rate, 2) AS overtime_pay, ROUND(Incentive_Allowance, 2) AS incentive_allowance, Other, ROUND(YTD_Total, 2) AS total_pay, CalYear
FROM salary_data
WHERE CalYear = 2025 AND jobTitle IN ('Mayor', 'Police Chief')
ORDER BY total_pay DESC
```

In calendar year 2025 (the most recent complete year of salary data), the police chief was paid more than the mayor.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811 total pay
2. Mayor (Craig Greenberg, Mayor Office): $158,116 total pay

The police chief's annual rate is $257,697, with regular pay of $251,278 and an incentive allowance of $7,613. The mayor's annual rate is $158,893, with regular pay of $158,116 and no incentive allowance. Neither shows overtime pay.

The difference in total pay is about $109,695, so the chief was paid roughly 1.7 times what the mayor was.

Note: these figures are pay components only (regular, overtime, incentive, other) and do not include benefits.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The Police Chief is the highest paid position, averaging $267,811 in total compensation for calendar year 2025, the most recent complete year of salary data.

Top positions by average total compensation, calendar year 2025:

1. Police Chief (Louisville Metro Police Department): $267,811
2. Director (Louisville Zoo): $213,466
3. Deputy Police Chief (Louisville Metro Police Department): $202,892
4. Fire Chief (Louisville Fire): $197,516
5. Deputy Mayor - Chief of Staff General Counsel (Mayor Office): $193,777

The next five are Asst Police Chief - Lt Colonel ($192,593), Inspector General ($182,969), Chief Information Officer ($178,711), Chief Financial Officer ($176,244) and Deputy Chief of Staff-Mayor's Office ($174,003).

The Police Chief earns about $54,345 more than the Zoo Director, who ranks second. Police positions hold three of the top ten spots. Most titles have a single employee, but Deputy Police Chief has 2 and Asst Police Chief has 4, so those figures are averages.

Compensation covers pay components only (regular, overtime, incentive, other); the data contains no benefits information.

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

That works out to roughly $15,059 per employee on average ($23,552,285.59 divided by 1,564). Individual amounts will vary, since this is a department-wide total. The figure covers overtime pay only, not regular, incentive, or other pay.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, ROUND(total_spend, 2) AS total_spend, sos_registered_agent
FROM summary_top_contractors
ORDER BY total_spend DESC
LIMIT 10
```

Five of the top 10 contractors by total spend list C T Corporation System in Frankfort as their registered agent: Louisville Gas & Electric, Motorola Solutions, Humana Health Plan, Genuine Parts and Waste Management of Kentucky.

1. Louisville Gas & Electric Company - $360.5M - C T Corporation System, 306 W Main St Suite 512, Frankfort, KY 40601
2. Hall Contracting of Kentucky Inc - $184.2M - Stephen M. Priebe, 3800 Crittenden Drive, Louisville, KY 40209
3. Motorola Solutions Inc - $91.7M - C T Corporation System, Frankfort, KY
4. Sullivan & Cozart Inc - $82.0M - Thomas E. Roma, Jr., Manion Stigger, LLP, 2301 River Road Suite 101, Louisville, KY 40206
5. Flynn Brothers Contracting Inc - $73.0M - Steve E. Mossholder, Jr., 4515 Bishop Ln Ste A, Louisville, KY 40218

The other five:
6. Louisville Paving Company Inc - $68.7M - Luke Fitzgerald, 15415 Shelbyville Road, Louisville, KY 40245
7. Humana Health Plan Inc - $67.0M - C T Corporation System, Frankfort, KY
8. Genuine Parts Company - $66.8M - C T Corporation System, Frankfort, KY
9. Waste Management of Kentucky LLC - $57.8M - C T Corporation System, Frankfort, KY
10. WEX Inc - $57.4M - Kentucky Secretary of State, 1025 Capital Center Drive Suite 201, Frankfort, KY 40601

WEX Inc lists the Kentucky Secretary of State itself as its agent. Hall Contracting, Sullivan & Cozart, Flynn Brothers and Louisville Paving each list an individual or law firm in Louisville.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Spending from grant-funded accounts totals $1,247,843,177.34 (about $1.25B) across the 102 funds in the data. These are payments charged to funds whose names mark them as grant, federal or pass-through money, not grant awards or money received. Each entry below is an accounting fund.

The largest funds, in order, are:

1. Grant Fund: $505.2M
2. Federally Funded: $151.6M
3. Pass Thru Federal Other: $122.9M
4. CAP KACA Funding: $75.3M
5. CARES Coronavirus Relief Fund (CRF): $73.8M

The single Grant Fund accounts for roughly 40% of the total, more than three times the next fund. Among the smallest funds, HOME YEAR 2012 shows just $74.02.

I am naming 5 of the 102 funds here.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount > 0
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment on record is $12.0M to Louisville Arena Authority Inc, paid through OMB Finance (invoice LAAFY23, dated 2022-10-31, FY2023).

Top payments listed in the results:

1. Louisville Arena Authority Inc: $12,000,000 (FY2023)
2. Motorola Solutions Inc: $11,593,677 (Emergency Services & MetroSafe, FY2009)
3. Louisville Arena Authority Inc: $10,800,000 each in FY2024, FY2025, FY2026 and FY2027
4. SHEEHAN LANDING LP: $10,617,313 (Office of Housing & Community Development, FY2026)
5. Kentucky Retirement Systems: $7,196,821 (OMB Finance, FY2011)

Louisville Arena Authority Inc appears in five of the ten rows, with a $10.8M payment in each of the four years after the $12.0M payment. The FY2027 payment falls in a year with incomplete data, so spending totals for that year are partial.

The Motorola Solutions and Kentucky Retirement Systems entries each appear twice with the same invoice number, date and amount (invoices 792463 and 940952). They look like duplicate records of one payment each, so the list holds eight distinct payments rather than ten. A repeated amount like the arena payments is not by itself evidence of wrongdoing.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT project, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE expenditure_type IN ('Capital', 'Metro Government Capital')
  AND project IS NOT NULL
  AND is_data_artifact = FALSE
GROUP BY project
ORDER BY total_spend DESC
LIMIT 15
```

The largest capital project by recorded spending is FY24 Metro Street Paving at $33.1M, followed by the 601 W Chestnut Building Purchase & Remodel at $31.3M. These figures are payments made to vendors, not amounts allocated or budgeted, so the records do not show how much was allocated to each project.

The five largest projects by payments:
1. FY24 Metro Street Paving: $33.1M
2. 601 W Chestnut Building Purchase & Remodel: $31.3M
3. FY25 Metro Street Paving: $26.4M
4. FY26 Metro Street Paving: $24.5M
5. FY23 Metro Street Paving: $22.6M

Next in size are the FY24 Louisville Affordable Housing Trust Fund ($17.7M), Belvedere Transformation ($13.5M), the FY25 Louisville Affordable Housing Trust Fund ($12.8M), FY24 Parks Deferred Maintenance ($12.6M) and East Market St Improvement Projects (NULU) ($12.4M).

Street paving appears as separate yearly projects (FY23 through FY26), and the Affordable Housing Trust Fund also appears by year (FY22 through FY25). Each year is listed as its own project, so those programs are larger in total than any single line suggests.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

Yes, some patterns are worth a closer look, but these records alone can't show that any purchase was split. In FY2025, many payee and department pairs received five or more payments between $4,000 and $4,999.99, and the table lists 25 such pairs, ordered by number of payments.

Top pairs by number of payments in that range:

1. Louisville Computer Guys Inc, Parks & Recreation: 120 payments, $528,000 total
2. Overdrive Inc, Louisville Free Public Library: 99 payments, $439,736
3. Louisville Gas & Electric Company, Facilities & Fleet Management: 35 payments, $156,149
4. Strand Associates Inc, Public Works & Assets: 33 payments, $146,420
5. Walker Mechanical Contractors Inc, Department of Corrections: 32 payments, $141,531

The most notable pair is Louisville Computer Guys Inc, whose payments average exactly $4,400 across 120 payments. Other uniform averages are Shaw Secure Solutions LLC at exactly $4,550 (15 payments) and Magnolia Dixie Crossings LLC at exactly $4,900 (17 payments).

Several other pairs are probably routine, since utility bills, library content purchases and similar recurring payments often come in similar amounts without any splitting.

Caveat: the records don't show purchase thresholds or which payments belonged to the same purchase. The $4,000 to $4,999.99 range was chosen for this search and is not a policy limit. Treat these results as a list to review, not as evidence of splitting.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2031
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
```

No results came back because fiscal year 2031 is beyond the data. Expenditures cover FY2008 through FY2027, and FY2027 is only partly loaded (through 2026-11-23). No payments exist yet for 2031. The agency name filter could also be a factor, but the year is the clear cause.

Try these instead:

1. How much did Louisville Fire spend in fiscal year 2026? (FY2026 is the most recent complete year.)
2. How much has Louisville Fire spent so far in fiscal year 2027? (This total is partial.)

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
