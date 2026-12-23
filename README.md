Hong Kong had 54 hot nights in 2025, days when the temperature never fell below 28°C. In the years before 1960 it averaged about two. This dataset has the low, mean and high temperature at the Hong Kong Observatory for each day since 1884, and a count of hot nights, very hot days and cold days for each year.

## What stands out

- **The six highest years for hot nights are 2020 to 2025.** The record is 61, in 2021. The last three of those years had 160 between them, more than all the recorded years before 1960 put together (122).
- **Very hot days are about four times as common as a generation ago.** There were about 45 a year in 2016 to 2025, against 10 in 1981 to 2010. The last five years averaged 53, about the level the Observatory [projected in 2012](https://www.weather.gov.hk/en/blog/00000127.htm) for the middle of the century (51). It also projected 96 hot nights by then; the last five years averaged 55.
- **Cold days have more than halved**, from about 28 a year before 1960 to 12 a year in 2016 to 2025. In 2019 there was one.
- **The hottest day on record at the Observatory is 9 August 2026**, at 36.9°C. The coldest is 18 January 1893, at 0.0°C.

## Data

- `data/yearly.csv`: one row per complete year from 1884, with the counts below, the mean temperature, and the year's highest and lowest.
- `data/daily.csv`: one row per day from 1 January 1884, with the lowest, mean and highest temperature in °C.

The Observatory's definitions: a hot night has a low of 28°C or more, a very hot day a high of 33°C or more, an extremely hot day a high of 35°C or more, and a cold day a low of 12°C or less.

DataHub counted the days. The counts and yearly means match the Observatory's published figures for each year from 2015 to 2025.

## Caveats

- **Part of the rise comes from the city itself.** Hong Kong grew up around the station. The Observatory says the long-term rise "[can also be attributed to local urbanisation](https://www.weather.gov.hk/en/blog/00000127.htm)", which it put at about 0.08°C a decade in the 20th century. Over about 120 years to 2012 the whole rise was about 0.12°C a decade. Cities warm nights more than days, which matters for hot nights.
- **Early counts of very hot days are not strictly comparable.** The thermometers' shelter or method [changed in 1933, 1947 and 1982](https://www.hko.gov.hk/tc/publica/tn/files/tn108.pdf). Very hot days jump from 1953 for reasons we could not find, and there were about 20 a year in the 1960s; the steep rise is recent.
- **The source has no data for 1940 to 1946.**
- **2026 is in the daily file only.** It joins the yearly table once December is in.
- **Daily means start in April 1884**, so that year has no yearly mean.
- **A hot night is judged on the whole day's low.** An afternoon storm that cools the air below 28°C rules the day out.

## Source and licence

Hong Kong Observatory, [Daily maximum, mean and minimum temperatures](https://data.gov.hk/en-data/dataset/hk-hko-rss-daily-temperature-info-hko), from DATA.GOV.HK. The Government of the Hong Kong Special Administrative Region and the Observatory own the intellectual property rights in the data.

The [DATA.GOV.HK terms](https://data.gov.hk/en/terms-and-conditions) allow free copying and sharing, commercial use included, if you credit the Government, the Observatory and DATA.GOV.HK and state who owns the rights. Users also agree to cover the Government against claims arising from their use. This is not a Creative Commons licence; CC BY 4.0 is the closest standard label.

See also [hot days and hot nights in Japan](https://datahub.io/core/japan-hot-days).

## Upkeep

Updated monthly. The Observatory adds a month of days at a time, and a job checks twice a month. A new year joins the yearly table in January or February.
