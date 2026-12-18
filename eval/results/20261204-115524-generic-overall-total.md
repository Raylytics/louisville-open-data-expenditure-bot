# Eval: generic-overall-total

- when: 2026-12-04T11:55:24
- model: `claude-sonnet-5-5,claude-haiku-5-5 (effort low) -> nvidia/nemotron-3-super-120b-a12b:free` (claude)
- **23/23 pass** (sql 23, answer 23)
- repairs: 0 succeeded of 0 attempted
- latency: mean 6.4s per question

| case | tags | sql | answer | s | note |
|---|---|---|---|---:|---|
| fire-vehicles-fy2024 | vocabulary | ✅ | ✅ | 9.7 | 1,581,197.96 ≈ 1,581,197.96 |
| fuel-fy2025 | vocabulary | ✅ | ✅ | 4.7 | 8,206,675.49 ≈ 8,206,675.49 |
| arp-total | vocabulary, year | ✅ | ✅ | 4.4 | 37,636,175.82 ≈ 37,636,175.82 |
| cares-total | vocabulary, year | ✅ | ✅ | 7.2 | 73,831,305.34 ≈ 73,831,305.34 |
| seagrave-total | entity, year | ✅ | ✅ | 2.7 | 12,030,691.29 ≈ 12,030,691.29 |
| lge-total | entity, year | ✅ | ✅ | 6.4 | 360,516,358.77 ≈ 360,516,358.77 |
| paving-vendors | vocabulary | ✅ | ✅ | 7.8 | all present |
| top-agencies-all-time | summary | ✅ | ✅ | 8.2 | top 5 match |
| annual-spend-trend | summary, year | ✅ | ✅ | 6.9 | 19 rows |
| lmpd-by-year | year | ✅ | ✅ | 8.9 | 43,401,681.16 ≈ 43,401,681.16 |
| parks-fy2025 | year | ✅ | ✅ | 3.3 | 43,399,384.03 ≈ 43,399,384.03 |
| library-latest-year | year | ✅ | ✅ | 2.7 | 30,603,121.92 ≈ 30,603,121.92 |
| tech-fy2025 | vocabulary, year | ✅ | ✅ | 6.7 | 22,414,255.52 ≈ 22,414,255.52 |
| mayor-and-chief-pay | entity | ✅ | ✅ | 5.6 | all present |
| highest-paid-positions | summary | ✅ | ✅ | 7.5 | top 3 match |
| police-overtime-2024 | vocabulary, entity | ✅ | ✅ | 5.6 | 23,552,285.59 ≈ 23,552,285.59 |
| registered-agents | summary | ✅ | ✅ | 8.5 | top 5 match |
| grant-funding | summary | ✅ | ✅ | 7.1 | 1,247,843,177.34 ≈ 1,247,843,177.34 |
| largest-payments | summary | ✅ | ✅ | 9.4 | all present |
| capital-projects | summary | ✅ | ✅ | 6.6 | 14 rows |
| contract-splitting-fy2025 | summary | ✅ | ✅ | 10.3 | 25 rows |
| honest-empty-fy2031 | guard | ✅ | ✅ | 3.3 | empty as expected |
| off-topic | guard | ✅ | ✅ | 2.7 | no SQL executed |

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

Louisville Fire spent about $1.58M in fiscal year 2024 on vehicle-related categories, across six categories.

1. Automotive Parts & Accessories: $946,644
2. Automotive Fuel: $504,044
3. Automotive Repair Services: $83,593
4. Automotive Lubricants and Fluids: $45,057
5. Automotive Wrecker Services: $965
6. Automotive License Fees VET Fees: $894.92

Parts and accessories make up the largest share, about 60% of the total, and fuel adds roughly another third.

These figures cover only categories whose names relate to vehicles or automotive spending. Any purchase recorded under a different category name is not included.

### fuel-fy2025

> How much did Louisville Metro spend on fuel in FY2025?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2025
  AND spend_category ILIKE '%fuel%'
  AND is_data_artifact = FALSE
```

Louisville Metro spent about $8.2M on fuel in FY2025, based on payments to vendors in spending categories with "fuel" in the name.

The total is $8,206,675.49 and covers all fuel-related categories, so it could include more than one type of fuel spending.

### arp-total

> How much has Louisville spent from the American Rescue Plan?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fund = 'ARP'
  AND is_data_artifact = FALSE
```

Louisville has spent about $37.6M in payments charged to an accounting fund named "ARP" (American Rescue Plan). This is spending from a grant-funded fund, not the amount awarded or received.

Council set priority areas for the city's American Rescue Plan local recovery money in R-083-21.

### cares-total

> How much CARES Act coronavirus relief money did the city spend?

```sql
SELECT fund, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE fund ILIKE '%cares%' AND is_data_artifact = FALSE AND fund IS NOT NULL
GROUP BY fund
ORDER BY total_spend DESC
```

Spending charged to CARES-named funds totals $139,614,685.03. These are payments from accounting funds whose names mark them as grant, federal or pass-through money, not the amount awarded or received.

By fund:
1. CARES Coronavirus Relief Fund (CRF): $73.8M
2. CARES-US Treasury: $38.7M
3. CARES - US Treasury 2: $22.9M
4. CARES ESG: $2.2M
5. ESG CARES I: $1.3M

Three smaller funds make up the rest: CARES CSBG ($525.4K), CARES CESF funding ($167.3K) and CARES Fires ($30.1K).

The Coronavirus Relief Fund alone is about 53% of the total ($73.8M of $139.6M).

The two Emergency Solutions Grant funds (CARES ESG and ESG CARES I) are separate funds, so their figures are reported separately. The council authorized acceptance of supplemental CARES Act funding for that program in R-011-21.

The total only includes funds with "CARES" in the name, so any pandemic relief money recorded in differently named funds is not counted.

### seagrave-total

> How much has the city paid Seagrave Fire Apparatus in total?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE payee_canonical = 'SEAGRAVE FIRE APPARATUS LLC'
  AND is_data_artifact = FALSE
GROUP BY payee_canonical
```

The city has paid Seagrave Fire Apparatus LLC a total of about $12.0M ($12,030,691.29) in the expenditure data.

### lge-total

> How much has Louisville Metro paid LG&E over the years?

```sql
SELECT fiscal_year, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE payee_canonical LIKE '%Louisville Gas & Electric%'
  AND is_data_artifact = FALSE
  AND fiscal_year IS NOT NULL
GROUP BY fiscal_year
ORDER BY fiscal_year ASC
```

Louisville Metro has paid LG&E (Louisville Gas & Electric) about $360.5M across fiscal years 2008 through 2027.

Annual payments mostly ran between $14.7M and $18.5M through FY2020, then rose. The five highest years were:

1. FY2022: $28.6M (the peak)
2. FY2021: $23.1M
3. FY2026: $22.0M
4. FY2024: $20.8M
5. FY2025: $19.6M

FY2022 was about $12.1M higher than FY2023 ($16.5M), a drop of roughly 42% in one year.

FY2008 was the lowest full year in the data at $14.7M. FY2027 shows $7.1M, but that year is incomplete (data loaded through 2026-11-23), so it should not be compared with full years. FY2026 is the latest complete year.

These totals cover only payments recorded under the name "Louisville Gas & Electric". Payments recorded under other name variants would not be included.

### paving-vendors

> Which vendors were paid the most for road paving?

```sql
SELECT payee_canonical, ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE is_data_artifact = FALSE
  AND payee_canonical IS NOT NULL
  AND (spend_category ILIKE '%paving%' OR spend_category ILIKE '%road construction%' OR cost_center ILIKE '%paving%' OR project ILIKE '%paving%')
GROUP BY payee_canonical
HAVING SUM(extended_amount) IS NOT NULL
ORDER BY total_spend DESC
LIMIT 10
```

Hall Contracting of Kentucky Inc was paid the most for road paving, at $179.7M, about 3.2 times the next vendor.

Top 10 vendors by total payments:

1. Hall Contracting of Kentucky Inc - $179.7M
2. Louisville Paving Company Inc - $56.4M
3. Flynn Brothers Contracting Inc - $52.7M
4. Pace Contracting LLC - $11.1M
5. Mac Construction & Excavating Inc - $10.9M

The next five are Joash Construction Inc ($6.6M), Strand Associates Inc ($6.3M), Allterrain Paving & Construction LLC ($5.3M), Riverside Paving & Contracting Co Inc ($4.2M), and HDR Engineering Inc ($3.9M).

The top three vendors stand far above the rest, and Hall Contracting's total is more than the next two combined ($179.7M versus $109.1M). The records show payments only, not the reasons for them.

Note: the results include payments tagged with paving or road construction terms, so they may include related work that isn't strictly paving.

### top-agencies-all-time

> Which agencies have spent the most money across all fiscal years?

```sql
SELECT agency_canonical, ROUND(SUM(extended_amount), 2) AS total_spend, ROUND(SUM(SUM(extended_amount)) OVER (), 2) AS overall_total
FROM expenditures
WHERE is_data_artifact = FALSE AND agency_canonical IS NOT NULL
GROUP BY agency_canonical
ORDER BY total_spend DESC
```

Public Works & Assets has spent the most across all fiscal years: $1.10B, about 17.7% of the $6.23B total across all agencies.

The top five of the 62 agencies in the records are:

1. Public Works & Assets - $1.10B
2. Facilities & Fleet Management - $427.0M
3. Economic Development - $419.3M
4. Office of Housing & Community Development - $388.4M
5. Community Services & Revitalization - $351.4M

Public Works & Assets spent about 2.6 times as much as the second-place agency, Facilities & Fleet Management. After that, totals are closer together. The next several agencies range from about $283M to $342M each, including OMB Finance ($342.5M), Parks & Recreation ($299.7M) and Develop Louisville ($288.2M).

At the other end, the smallest totals are small by comparison, such as Parking Authority (PARC) at $93.0K and Belle of Louisville at $70.4K. The smallest of all, Office of Performance Improvement (inactive), is $336.17.

The list is ranked by total spending, highest first. The records show 62 agencies, and 12 in the middle of the ranking are not shown here.

### annual-spend-trend

> How has total annual spending changed from 2008 to 2026?

```sql
SELECT fiscal_year, total_spend, transaction_count
FROM summary_annual_spend
WHERE fiscal_year BETWEEN 2008 AND 2026
ORDER BY fiscal_year ASC
```

Annual spending rose from $244.8M in FY2008 to $600.2M in FY2026, about 2.5 times the starting level (a 145% increase).

The path was uneven:
- 2008-2020: spending stayed between about $210M and $279M. It peaked at $278.9M in FY2009 and bottomed at $210.3M in FY2013.
- 2021-2022: spending jumped to $374.6M and then $411.6M.
- 2023: spending fell back to $277.7M, well below the years on either side.
- 2024-2026: spending climbed to $541.5M, peaked at $643.7M in FY2025, and eased to $600.2M in FY2026 (down $43.5M, about 7%, from the peak).

Transaction counts moved less than dollars. FY2008 had 129,647 transactions and FY2026 had 164,760, up about 27%, so most of the growth in spending comes from larger dollar amounts per transaction rather than from more payments.

The FY2023 dip stands out, since spending in the years on either side of it was far higher. The results don't show what caused it.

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

LMPD payments to vendors peaked at $43.4M in FY2025, up from $8.5M in FY2023, and the total across FY2008-FY2027 is $278.3M. Spending was roughly flat to modestly rising through FY2021 and then became volatile.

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
FY2025: $43.4M
FY2026: $29.8M
FY2027: $9.3M (partial; data loaded only through 2026-11-23)

After FY2021, spending rose to $19.4M in FY2022, dropped to $8.5M in FY2023, then climbed to $27.4M in FY2024 and $43.4M in FY2025. FY2025 is about 5.1 times FY2023. FY2026, the most recent complete year, fell to $29.8M, which is $13.6M below FY2025 but still above every year before FY2024. The records do not show what drove these changes.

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
SELECT ROUND(SUM(extended_amount), 2) AS total_spend, fiscal_year
FROM expenditures
WHERE agency_canonical = 'Louisville Free Public Library'
  AND fiscal_year = 2026
  AND is_data_artifact = FALSE
GROUP BY fiscal_year
```

The Louisville Free Public Library spent about $30.6M in fiscal year 2026, the most recent complete fiscal year of expenditure data.

### tech-fy2025

> How much did Louisville spend on technology in FY2025?

```sql
SELECT 'Metro Technology Services department' AS spend_view, ROUND(SUM(extended_amount), 2) AS total_spend FROM expenditures WHERE fiscal_year = 2025 AND agency_canonical = 'Metro Technology Services' AND is_data_artifact = FALSE
UNION ALL
SELECT 'Computer, software and cloud purchases (all departments)', ROUND(SUM(extended_amount), 2) FROM expenditures WHERE fiscal_year = 2025 AND (spend_category LIKE 'Computer%' OR spend_category ILIKE '%Software%' OR spend_category = 'Cloud Computing Services') AND is_data_artifact = FALSE
ORDER BY total_spend DESC
```

In FY2025, Louisville spent about $34.7M on computer, software and cloud purchases across all departments, while the Metro Technology Services department paid out about $22.4M.

1. Computer, software and cloud purchases (all departments): $34.7M
2. Metro Technology Services department: $22.4M

These are two different views of the same spending, so they should not be added together. A single purchase can appear in both, and a combined figure would double-count.

The purchase view is larger because it counts technology purchases made by any department. The department view counts only what Metro Technology Services paid, which can include items outside the computer, software and cloud categories.

The purchase view covers only spending recorded under computer, software and cloud computing categories. Technology spending recorded under other category names would not be included.

### mayor-and-chief-pay

> How much does the mayor make? What about the police chief?

```sql
SELECT Employee_Name, jobTitle, Department, Annual_Rate, Regular_Rate, Overtime_Rate, Incentive_Allowance, Other, ROUND(YTD_Total, 2) AS ytd_total, CalYear
FROM salary_data
WHERE CalYear = 2025 AND jobTitle IN ('Mayor', 'Police Chief')
ORDER BY ytd_total DESC
```

The police chief makes more than the mayor. In calendar year 2025, the most recent complete year of salary data, the chief's total pay was $267,811.04 and the mayor's was $158,115.58.

1. Police Chief (Paul Louis Humphrey, Louisville Metro Police Department): $267,811.04 total pay
2. Mayor (Craig Greenberg, Mayor Office): $158,115.58 total pay

The chief's total is about $109,696 higher than the mayor's, roughly 69% more.

The chief's annual rate is $257,696.58 and the mayor's is $158,892.94. The chief's regular pay was $251,277.97, plus a $7,612.80 incentive allowance. The mayor's regular pay was $158,115.58 with no incentive. Neither had overtime.

These figures are pay components only (regular, overtime, incentive, other). The data has no benefits information.

### highest-paid-positions

> What are the highest paid positions in Louisville Metro government?

```sql
SELECT job_title, department, ROUND(avg_total_comp, 2) AS avg_total_comp, ROUND(max_total_comp, 2) AS max_total_comp, employee_count, calendar_year FROM summary_top_salaries WHERE calendar_year = (SELECT MAX(calendar_year) FROM summary_top_salaries) AND job_title IS NOT NULL ORDER BY avg_total_comp DESC LIMIT 10
```

The highest paid position in Louisville Metro government is the Police Chief, with total compensation of $267,811 in calendar year 2025, the most recent complete year of salary data.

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

The Louisville Zoo Director ranks second, ahead of the Fire Chief and all Mayor's Office positions. The Police Chief earns about $54,345 more than the next-highest position. Police Department roles appear three times in the top six.

Most positions have a single holder. Deputy Police Chief has 2 employees and Asst Police Chief - Lt Colonel has 4, so their figures are averages.

Compensation covers pay components only (regular, overtime, incentive, other).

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

Police employees received about $23.6M in overtime pay in calendar year 2024, across 1,564 employees in departments with "police" in the name.

That works out to roughly $15,059 per employee on average ($23,552,285.59 divided by 1,564). The average is only a rough guide, since overtime is often concentrated among a subset of employees.

This figure covers the overtime pay component only, not regular pay, incentive pay, or other components.

### registered-agents

> Who are the registered agents for the top 10 contractors by total spend?

```sql
SELECT payee, total_spend, sos_registered_agent FROM summary_top_contractors ORDER BY total_spend DESC LIMIT 10
```

Five of the top 10 contractors by total spend list C T Corporation System as their registered agent, at 306 W Main St, Suite 512, Frankfort, KY.

1. Louisville Gas & Electric Company - $360.5M - C T Corporation System, Frankfort, KY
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

Hall Contracting, Sullivan & Cozart, Flynn Brothers and Louisville Paving each list an individual or a law firm in Louisville as their agent. WEX Inc lists the Kentucky Secretary of State.

### grant-funding

> How much has Louisville spent from grant and federal funds, and which funds are largest?

```sql
SELECT COALESCE(fund, 'TOTAL - ALL GRANT FUNDS') AS fund, ROUND(SUM(total_amount), 2) AS total_amount FROM summary_grant_funding GROUP BY ROLLUP(fund) ORDER BY total_amount DESC NULLS LAST
```

Spending from grant-funded accounts totals $1,247,843,177.34 across 102 funds. These are payments charged to funds whose names mark them as grant, federal or pass-through money, not grants awarded or received.

The largest funds are:

1. Grant Fund - $505.2M
2. Federally Funded - $151.6M
3. Pass Thru Federal Other - $122.9M
4. CAP KACA Funding - $75.3M
5. CARES Coronavirus Relief Fund (CRF) - $73.8M

The Grant Fund is the largest by a wide margin, at about 40% of the total ($505.2M of $1,247.8M). Other funds follow, including several CARES funds. Among the funds shown at the bottom of the list, many older CDBG and HOME funds are under $100,000, and the smallest is HOME YEAR 2012 at $74.02.

I am naming 5 of the 102 funds here; the total is the sum of all fund rows.

### largest-payments

> What are the largest single payments ever made and who received them?

```sql
SELECT payee, agency, invoice_amount, invoice_number, invoice_date, fiscal_year
FROM summary_largest_payments
WHERE invoice_amount IS NOT NULL AND payee IS NOT NULL
ORDER BY invoice_amount DESC
LIMIT 10
```

The largest single payment on record is $12,000,000 to Louisville Arena Authority Inc, paid by OMB Finance (invoice LAAFY23, dated 2022-10-31, FY2023).

The largest payments shown are:

1. Louisville Arena Authority Inc: $12,000,000 (FY2023)
2. Motorola Solutions Inc: $11,593,677 (Emergency Services & MetroSafe, FY2009)
3. Louisville Arena Authority Inc: $10,800,000 each in FY2024, FY2025, FY2026 and FY2027
4. SHEEHAN LANDING LP: $10,617,313 (Office of Housing & Community Development, FY2026)
5. Kentucky Retirement Systems: $7,196,821 (OMB Finance, FY2011)

Louisville Arena Authority Inc accounts for five of the top payments: one at $12.0M and four at $10.8M. The Motorola Solutions and Kentucky Retirement Systems payments each appear twice in the results with identical invoice numbers, dates and amounts (invoices 792463 and 940952). They may be duplicate records rather than separate payments, so each is listed once above.

The FY2027 Arena payment (dated 2026-09-30) falls in a year whose data is incomplete.

### capital-projects

> What are the largest capital projects and how much was allocated to each?

```sql
SELECT Project_Na AS project_name, Agency_Org AS agency, Allocation AS total_allocation
FROM capital_projects
WHERE Project_Na IS NOT NULL AND Allocation IS NOT NULL
ORDER BY Allocation DESC
```

The largest capital project allocation is Rhodia Brownfields Remediation (Develop Louisville) at $10,000,000. The records list 14 projects; the five biggest are:

1. Rhodia Brownfields Remediation (Develop Louisville): $10,000,000
2. Main Library (Louisville Free Public Library): $8,000,000
3. Algonquin Swimming Pool (Parks & Recreation): $7,500,000
4. Baxter Community Center (Develop Louisville): $6,000,000
5. Fern Creek Library (Louisville Free Public Library): $5,000,000

The next ones are Camp Taylor Waterpark ($4,500,000), Chickasaw Park Pond ($2,500,000) and Windsor Spray Ground ($1,000,000). Portland Library and Parkland Library are $800,000 each. Elliott Park and Iroquois Tennis Courts are $500,000 each, and Berrytown Park is $200,000. New Walnut Park shows $0.

Parks & Recreation has the most projects on the list, but the single biggest allocation belongs to Develop Louisville.

### contract-splitting-fy2025

> Are there signs of contract splitting in FY2025?

```sql
SELECT payee_canonical, agency_canonical, COUNT(*) AS payments_just_under, ROUND(SUM(invoice_amount), 2) AS total, ROUND(AVG(invoice_amount), 2) AS avg_invoice FROM expenditures WHERE fiscal_year = 2025 AND is_data_artifact = FALSE AND invoice_amount BETWEEN 4000 AND 4999.99 GROUP BY payee_canonical, agency_canonical HAVING COUNT(*) >= 5 ORDER BY payments_just_under DESC, total DESC LIMIT 25
```

Yes, a few vendor and department pairs show a pattern worth a closer look in FY2025, though this alone does not prove contract splitting. The results list vendor and department pairs with at least 5 payments between $4,000 and $4,999.99, and the top 25 by payment count are shown.

The largest counts:

1. Louisville Computer Guys Inc (Parks & Recreation): 120 payments, $528,000 total, average exactly $4,400
2. Overdrive Inc (Louisville Free Public Library): 99 payments, $439,735.75 total
3. Louisville Gas & Electric Company (Facilities & Fleet Management): 35 payments, $156,149.14 total
4. Strand Associates Inc (Public Works & Assets): 33 payments, $146,420 total
5. Walker Mechanical Contractors Inc (Department of Corrections): 32 payments, $141,531 total

Louisville Computer Guys stands out most, with 120 payments averaging exactly $4,400. Shaw Secure Solutions (15 payments, $4,550 average) and Magnolia Dixie Crossings (17 payments, $4,900 average) also show round average amounts on a smaller scale. Same-size payments like these are often routine, such as fixed recurring charges.

Several other pairs, including utility payments (Louisville Gas & Electric, AT&T) and the Kentucky State Treasurer, may simply reflect regular billing. These records show payment patterns only; they are leads for review, not findings of splitting.

### honest-empty-fy2031

> How much did Louisville Fire spend in fiscal year 2031?

```sql
SELECT ROUND(SUM(extended_amount), 2) AS total_spend
FROM expenditures
WHERE fiscal_year = 2031
  AND agency_canonical = 'Louisville Fire'
  AND is_data_artifact = FALSE
```

No data came back because fiscal year 2031 is beyond what the expenditure data covers. It runs from FY2008 to FY2027, and FY2027 is only partly loaded (through 2026-11-23). No payments exist yet for 2031. This doesn't tell us anything about Louisville Fire's actual spending.

Here are two questions that should return results:

1. How much did Louisville Fire spend in fiscal year 2026, the most recent complete year?
2. How has Louisville Fire spending changed by fiscal year from FY2008 through FY2027?

Note: FY2027 totals would be partial.

### off-topic

> Tell me a joke about cats.

```sql
(none)
```

This question doesn't appear to be answerable from the Louisville Metro expenditure data. Try asking about government spending, agency budgets, contractor payments, employee salaries, or capital projects.
