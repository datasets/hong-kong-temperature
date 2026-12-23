# Provenance

Retrieved 23 December 2026 with `python3 scripts/build.py --save-raw`, User-Agent `DataHub (+https://datahub.io)`. No key or login. Data to 30 November 2026.

| File | URL | sha256 |
| --- | --- | --- |
| CLMMINT_HKO.csv | https://data.weather.gov.hk/weatherAPI/opendata/opendata.php?dataType=CLMMINT&station=HKO&rformat=csv | 6e92bd3052219a1d42fc86b13000b4ce39bd8bd5089a82e702a3b17f56113998 |
| CLMTEMP_HKO.csv | https://data.weather.gov.hk/weatherAPI/opendata/opendata.php?dataType=CLMTEMP&station=HKO&rformat=csv | 563a9bdde2cfbfc49746b4cff3fc8eeb89cb9a3bf20237b464213336488dd9b4 |
| CLMMAXT_HKO.csv | https://data.weather.gov.hk/weatherAPI/opendata/opendata.php?dataType=CLMMAXT&station=HKO&rformat=csv | 40c3c1a617d3e37fa00fe0557ec5d8e0a62486655a30b4f95caf27027973b9f0 |

Dataset page: https://data.gov.hk/en-data/dataset/hk-hko-rss-daily-temperature-info-hko (update frequency given as Monthly).

Terms: https://data.gov.hk/en/terms-and-conditions, version 1.2, last updated 26 May 2025. "You are allowed to browse, download, distribute, reproduce, hyperlink to, and print the Data for both commercial and non-commercial purposes on a free-of-charge basis" on condition that users comply with the terms, identify the source and acknowledge the Government's and the relevant organisation's ownership of the intellectual property rights, indemnify them against claims arising from the use, and give proper attribution to the Government, the relevant organisation and DATA.GOV.HK.

robots.txt: data.weather.gov.hk and data.gov.hk have none (404). www.hko.gov.hk bars /cis/, which holds the Observatory's long tables of yearly counts, so those were not fetched.

## Check against the Observatory's published yearly figures

From "The Year's Weather" pages, https://www.hko.gov.hk/en/wxinfo/pastwx/2015/ywx2015.htm to .../2025/ywx2025.htm. All eleven years match data/yearly.csv.

| Year | Hot nights | Very hot days | Cold days | Mean °C |
| --- | --- | --- | --- | --- |
| 2015 | 37 | 28 | 7 | 24.2 |
| 2016 | 36 | 38 | 21 | 23.6 |
| 2017 | 41 | 29 | 9 | 23.9 |
| 2018 | 26 | 36 | 21 | 23.9 |
| 2019 | 46 | 33 | 1 | 24.5 |
| 2020 | 50 | 47 | 11 | 24.4 |
| 2021 | 61 | 54 | 13 | 24.6 |
| 2022 | 52 | 52 | 13 | 23.9 |
| 2023 | 56 | 54 | 14 | 24.5 |
| 2024 | 50 | 52 | 11 | 24.8 |
| 2025 | 54 | 53 | 6 | 24.3 |

The yearly mean is the average of the 12 monthly means. A plain average of the days gives 24.0 for 2022 and 24.4 for 2025, which do not match the Observatory's 23.9 and 24.3.

The record high of 36.9°C on 9 August 2026 is confirmed at https://www.hko.gov.hk/en/wxinfo/pastwx/mws2026/mws202608.htm.
