More people now die on bikes than in cars on Dutch roads. In 2025, 281 cyclists were killed, against 228 people in cars. In 1996 it was 239 cyclists and 609 people in cars. This dataset counts everyone killed in a road accident in the Netherlands since 1996, by how they were travelling, their age and their sex.

Updated annually, in spring (see Upkeep). The newest year is 2025, and its figures are final.

## What stands out

- **Deaths in cars plunged; deaths on bikes did not.** Deaths of people in cars fell by 63% between 1996 and 2025. Deaths of cyclists are 18% higher than in 1996. The peak was 290 in 2022.
- **Most cyclists killed are 70 or older.** They were 57% of those killed in 2021–2025, up from 35% in 1996–2000. That is almost 150 deaths a year, against about 80. The number of cyclists under 20 killed fell from about 54 a year to 21.
- **At least four in ten were on an e-bike.** Statistics Netherlands puts it at ["at least 41 percent"](https://www.cbs.nl/en-gb/news/2026/15/more-road-traffic-deaths-in-2025) of the cyclists killed in 2025. The table behind this dataset counts e-bikes as bikes and doesn't split them out.
- **The long fall in road deaths has gone into reverse.** They dropped from 1,251 in 1996 to 570 in 2013 and 2014. In 2025 there were 759, the most since 2007.
- **In 2025, three in four were men.** That year 575 men and 184 women were killed. The whole rise since 2024 was among men.
- **Mobility scooters are a growing part of the toll.** About 47 users a year were killed in 2021–2025, up from about 7 a year in 1996–2000.

## Data

- `data/by-traveller.csv`: deaths by year and type of road user, with men, women and the share of all deaths. Start here.
- `data/by-age.csv`: the same by age group, from under 15 to 80 and over.
- `data/detail.csv`: every combination of year, road user, age and sex. It has no totals, so you can add up the rows.

## Caveats

- **These are counts, not risks.** They don't allow for how much people cycle or drive, or for the growing number of older people. Allowing for population and age, Statistics Netherlands says, deaths of cyclists aged 70 and over have ["not risen over the past 25 years"](https://www.cbs.nl/en-gb/news/2026/15/more-road-traffic-deaths-in-2025).
- **Who counts.** Anyone who died within 30 days of an accident on a public road in the Netherlands, including visitors from abroad, though CBS [has no way to check](https://www.cbs.nl/nl-nl/onze-diensten/methoden/onderzoeksomschrijvingen/korte-onderzoeksbeschrijvingen/verkeersdoden) that it has all of those. Murder and suicide are left out. The year is that of the accident.
- **Small numbers jump about.** Six people were killed in vans and lorries in 2024 and 40 in 2025. Use averages over several years for the smaller groups.

## Source and licence

Source: Statistics Netherlands (CBS), StatLine table 71936ned, [Deaths from road accidents in the Netherlands by type of road user](https://opendata.cbs.nl/statline/#/CBS/nl/dataset/71936ned/table) (in Dutch), changed on 9 April 2026 and downloaded on 23 December 2026. The rows as downloaded are in [`archive/`](https://github.com/datasets/netherlands-road-deaths/tree/main/archive).

Licence: CC BY 4.0. CBS's [copyright page](https://www.cbs.nl/en-gb/about-us/website/copyright) says: "Unless otherwise stated, the content of this website is subject to Creative Commons Attribution (CC BY 4.0). This means that the re-use of the content of this site is permitted, provided Statistics Netherlands is cited as the source." The table's own notes allow copying as long as CBS is named as the source. DataHub translated the labels and worked out the shares; CBS does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/netherlands-road-deaths/blob/main/.github/workflows/update.yml) checks the CBS table in April, May, June and July. CBS adds a year each spring, and expects the 2026 figures in the second quarter of 2027. The build stops if codes or labels change, a figure is missing, or the parts don't add up to CBS's totals. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
