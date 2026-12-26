# Land-Use Efficiency and Crop Yield Trends in the European Union

A data-driven assessment of agricultural sustainability in the EU using FAOSTAT data (1995-2024).

![North-South yield gap of four crops from 1995 to 2024](figures/north_south_yield_gap.png)

## Motivation

Sustainable biomass production is essential for the EU Green Deal and the European Bioeconomy Strategy. This project investigates how crop yields and land use have evolved across six EU agricultural producers (Germany, France, Italy, Spain, Portugal, and the Netherlands) over three decades. The analysis aims to identify which countries have achieved productivity gains without expanding their agricultural land, and whether the historical yield gap between Northern and Southern producers has narrowed over time.

## Research Questions

1. How have crop yields evolved in the EU over the last 30 years?
2. Which EU countries achieve higher yields without expanding agricultural land?
3. Are Southern EU countries converging or diverging from Northern EU yield levels?

## Key Findings

### North-South yield gap

The gap is the yield of the North (Germany, France, the Netherlands) minus the yield of the South (Italy, Spain, Portugal). A positive value means that the North leads.

| Crop | Gap 1995-1999 (t/ha) | Gap 2015-2024 (t/ha) | Trend per decade (t/ha, 95% interval) |
|---|---|---|---|
| Grapes | +2.4 | -0.1 | -1.1 (-1.4 to -0.8) |
| Maize | -0.3 | -1.6 | -0.6 (-0.9 to -0.3) |
| Wheat | +4.4 | +3.5 | -0.3 (-0.5 to -0.2) |
| Sugar beet | +10.6 | +6.9 | -1.8 (-4.1 to +0.4) |

- **Grapes:** The Southern producers have closed the gap. More than a third of the change comes from falling yields in the North.
- **Maize:** The Southern producers have extended their lead. Spain has exceeded the Northern average in every year since 1996.
- **Wheat:** The Northern yields remain considerably higher, but the gap has narrowed slowly.
- **Sugar beet:** The Northern yields remain higher. The gap varies too much from year to year to show a clear trend.

### Higher yields on less land

![Change in yield and harvested area by crop and country](figures/yield_vs_area_change_by_crop.png)

A case is one crop in one country. In 15 of 23 cases, the yield rose while the harvested area shrank. This is not always an efficiency gain, because production fell by more than 5% in 10 of these cases.

- **More from less land (5 cases):** Grapes and wheat in Spain, and sugar beet in Germany, the Netherlands, and France. Production was stable or higher.
- **Higher yield, less production (10 cases):** For example, sugar beet in Italy (production -90%) and wheat in Portugal (production -84%). These sectors shrank.

Sugar beet in Portugal is not included, because FAOSTAT reports no harvested area after 2017.

## Methods

- Data cleaning and interpolation of missing values within each country-crop-element group.
- Weighted regional yield computed as the sum of production divided by the sum of area harvested. This approach ensures that larger producers contribute proportionally to the regional figure.
- Comparison of area, yield, and production between two periods (averages of 1995-97 and 2022-24), repeated with five-year averages.
- Linear trend of the yield gap with Newey-West standard errors, because neighbouring years are not independent.
- Python functions in a small package with unit tests; the notebooks contain the analysis and the charts.

## Tools

Python (3.11 or newer), Jupyter Notebook, pandas, NumPy, statsmodels, matplotlib, seaborn, pytest

## How to Reproduce

```bash
git clone https://github.com/alirezahsni98/eu-crop-yield-analysis.git
cd eu-crop-yield-analysis
pip install -r requirements.txt
jupyter lab
```

Then run the notebooks in order (01 to 04). The command `pytest` runs the tests.

## Project Structure

```
eu-crop-yield-analysis/
├── data/
│   ├── raw/
│   │   └── FAOSTAT_data_en_1-8-2026.csv
│   └── processed/
│       ├── eu_stat_cleaned.csv
│       └── eu_stat_joined.csv
├── notebooks/
│   ├── 01_data_loading_cleaning.ipynb
│   ├── 02_yield_trends.ipynb
│   ├── 03_yield_efficiency.ipynb
│   └── 04_north_south_gap.ipynb
├── src/
│   └── eu_crop_yields/
│       ├── config.py      # paths, countries, crops, and colours
│       ├── data.py        # selection, gap filling, and annual yield
│       └── analysis.py    # regional yields, changes, and trends
├── tests/
│   ├── test_data.py
│   └── test_analysis.py
├── figures/
│   ├── grapes_yield_evolution.png
│   ├── maize_corn_yield_evolution.png
│   ├── sugar_beet_yield_evolution.png
│   ├── wheat_yield_evolution.png
│   ├── yield_vs_area_change_by_crop.png
│   └── north_south_yield_gap.png
├── README.md
├── LICENSE
├── pyproject.toml
└── requirements.txt
```

## Data Source

FAO. 2026. *FAOSTAT Statistical Database*. Accessed 8 January 2026. https://www.fao.org/faostat/. Licence: CC BY-4.0.

## Discussion: Implications for sustainable biomass production

The findings indicate that the EU's productivity gains are unevenly distributed across crops and countries. Yield and area alone are not sufficient to assess land-use efficiency: in two thirds of the cases with a higher yield on less land, production fell by more than 5%. Therefore, a sustainable EU biomass strategy should differentiate by crop and consider production together with yield and area.

The data show what has changed, but not why. The following reasons are possible, but they were not tested in this project:

- **Sugar beet:** The EU sugar market reform of 2006 reduced the production quotas. Italy and Spain were among the four member states that gave up at least half of their quota (European Court of Auditors, 2010).
- **Grapes:** Wines with a protected designation of origin or geographical indication have a maximum yield per hectare in their product specification (Regulation (EU) No 1308/2013, Article 94). Lower yields can therefore also be a choice for quality.
- **Wheat:** Moore and Lobell (2015) attribute approximately 10% of the stagnation of European wheat and barley yields to climate trends and name changes in agricultural and environmental policies as likely further reasons.

## References

The following peer-reviewed sources and institutional reports informed
the discussion and interpretation of findings in this project.

**On EU crop yield trends and climate fingerprints:**

Moore, F. C., & Lobell, D. B. (2015). The fingerprint of climate trends
on European crop yields. *Proceedings of the National Academy of Sciences*,
*112*(9), 2670-2675. https://doi.org/10.1073/pnas.1409606112

Hristov, J., Toreti, A., Pérez Domínguez, I., Dentener, F., Fellmann, T.,
Elleby, C., Ceglar, A., Fumagalli, D., Niemeyer, S., Cerrani, I.,
Panarello, L., & Bratu, M. (2020). *Analysis of climate change impacts
on EU agriculture by 2050* (EUR 30078 EN). Publications Office of the
European Union. https://doi.org/10.2760/121115

**On maize C4 physiology and temperature thresholds:**

Crafts-Brandner, S. J., & Salvucci, M. E. (2002). Sensitivity of
photosynthesis in a C4 plant, maize, to heat stress. *Plant Physiology*,
*129*(4), 1773-1780. https://doi.org/10.1104/pp.002170

Schlenker, W., & Roberts, M. J. (2009). Nonlinear temperature effects
indicate severe damages to US crop yields under climate change.
*Proceedings of the National Academy of Sciences*, *106*(37), 15594-15598.
https://doi.org/10.1073/pnas.0906865106

**On climate change impacts on European viticulture:**

Fraga, H., García de Cortázar Atauri, I., Malheiro, A. C., & Santos,
J. A. (2016). Modelling climate change impacts on viticultural yield,
phenology and stress conditions in Europe. *Global Change Biology*,
*22*(11), 3774-3788. https://doi.org/10.1111/gcb.13382

van Leeuwen, C., Sgubin, G., Bois, B., Ollat, N., Schultz, H. R.,
Zavaglia, V., & Quénol, H. (2024). Climate change impacts and
adaptations of wine production. *Nature Reviews Earth and Environment*,
*5*, 258-275. https://doi.org/10.1038/s43017-024-00521-5

**On EU grain production and technology-driven yield gains:**

Pinke, Z., Decsi, B., Jámbor, A., Kardos, M. K., Kern, Z., Kozma, Z.,
& Ács, T. (2022). Climate change and modernization drive structural
realignments in European grain production. *Scientific Reports*, *12*,
7374. https://doi.org/10.1038/s41598-022-10670-6

**On EU market rules for sugar and wine:**

European Court of Auditors. (2010). *Has the reform of the sugar market
achieved its main objectives?* (Special Report No 6/2010). Publications
Office of the European Union.
https://www.eca.europa.eu/lists/ecadocuments/sr10_06/sr10_06_en.pdf

Regulation (EU) No 1308/2013 of the European Parliament and of the Council
of 17 December 2013 establishing a common organisation of the markets in
agricultural products. *Official Journal of the European Union*, L 347,
671-854. https://eur-lex.europa.eu/eli/reg/2013/1308/oj/eng


## Limitations

While this project provides a data-driven assessment of crop yield trends and
land-use efficiency across six EU countries, several limitations should be
considered when interpreting the findings.

Initially, the analysis is restricted to six countries and four crops.
While these were selected to represent the major EU agricultural producers
and economically significant crops, they do not capture the full diversity
of the EU-27. Consequently, the findings should not be generalised beyond
the scope of this study without further investigation.

Secondly, the dataset does not include variables such as fertiliser
application, irrigation infrastructure, soil quality, climate data, or
cultivar information. While these factors are crucial for a comprehensive
understanding of yield determinants, they were not available within the
FAOSTAT extract used in this project. Therefore, the observed yield trends
could be influenced by factors that this analysis does not account for.

Additionally, the annual yield was computed as production divided by
harvested area, rather than imported directly as a pre-calculated variable.
While this approach is methodologically sound and consistent with standard
agronomic definitions, it implies that any measurement error in either the
production or area figures could propagate into the yield estimates.

Furthermore, the North-South regional grouping is a simplification.
Germany, France, and the Netherlands were grouped as Northern producers,
while Italy, Spain, and Portugal were grouped as Southern producers.
While this grouping reflects broad agro-climatic differences, it does not
consider the considerable internal variability within each region.

In addition, the groups in the land-use comparison depend to some extent on
the chosen years. With five-year averages, 3 of the 23 cases move to another
group. The dataset also contains no trade data, so the analysis cannot show
whether imports replaced the production that some countries lost.

Lastly, FAOSTAT reports no harvested area for sugar beet in Portugal after
2017. Portugal was therefore excluded from the land-use comparison for this
crop.

## Tools and Acknowledgements

AI assistance tools, including ChatGPT and Claude, were used for writing and reviewing code, testing, visualization refinement, and documentation. The research design is my own, and I am responsible for all decisions and interpretations.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Contact

Alireza Hosseini  
LinkedIn: https://www.linkedin.com/in/alirezahs


Email: seyedalireza.hosseini@uni-hohenheim.de


