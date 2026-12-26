65.5% of American households owned their home in the third quarter of 2026. That is down from a peak of 69.2% in 2004, at the height of the housing bubble, and close to the 63% to 66% range of the 1960s to the early 1990s. Meanwhile 7.6% of rental homes stood empty, the highest rental vacancy rate since 2014. This dataset gives the homeownership rate every quarter since 1964, and the rental and homeowner vacancy rates since 1956, for the US and its four regions, from the US Census Bureau.

## What stands out

- **Homeownership fell for 12 years after the 2004 peak**, to 62.9% in mid-2016, equal to the lowest in the series (1964 and 1965), before recovering.
- **Rental vacancy peaked at 11.1% in 2009**, after the housing crash; its low was 5.0%, in 1978 and again in 1980 and 1981.
- **The Midwest has the highest homeownership and the West the lowest**: 69.5% against 60.6% in the third quarter of 2026.

## Data

- `data/us-homeownership-rate.csv`: one row per quarter and region from 1956: the homeownership rate (from 1964), the rental vacancy rate and the homeowner vacancy rate, all in per cent and not seasonally adjusted. Regions are the US as a whole and the Northeast, Midwest, South and West.

The homeownership rate is the share of households that own the home they live in. Census revised some years after changes in methods and population controls (for example 1979, 1993 and 2002) and prints both versions; the revised one is kept here. The survey was disrupted in 2020, when the rate jumped to 67.9% in the second quarter (Census could not measure how much of that came from the disruption), and was not run in October 2025 during the federal funding lapse, so the fourth quarter of 2025 rests on two months and is flagged.

## Source and licence

US Census Bureau, Current Population Survey/Housing Vacancy Survey, [historical tables](https://www.census.gov/housing/hvs/data/histtabs.html) 14 (homeownership rates for the US and regions), 1 (rental vacancy rates) and 2 (homeowner vacancy rates), released 28 October 2026. As a work of the US federal government the data are in the public domain (17 USC 105); Census [asks to be cited](https://www.census.gov/about/policies/citation.html).

## Upkeep

Updated quarterly. Census publishes the Housing Vacancy Survey about four weeks after each quarter ends; a GitHub Actions job runs monthly, rebuilds the file with `python3 scripts/build.py` (it needs openpyxl), runs a data check (no empty, shrunken or reshaped file, no lost quarters) and commits to the main branch if it passes. The figures quoted above are for the third quarter of 2026.
