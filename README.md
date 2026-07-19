```markdown
# Basketball IQ vs. Kalshi: Evaluating Prediction Market Accuracy Against Statistical Models in College Basketball

## Overview

Basketball IQ is a college basketball analytics research project investigating whether statistical forecasting models can outperform market-based probability estimates.

The project compares Basketball IQ statistical forecasts against Kalshi prediction market probabilities across NCAA basketball games, evaluating prediction accuracy, confidence calibration, and forecasting behaviour.

## Research Timeline

**December 2025 – March 2026**

## Research Question

Can statistical models built from basketball performance metrics produce more accurate predictions than prediction market probabilities?

## Dataset

The study analysed:

- **1,544 completed NCAA basketball games**
- **468 direct Basketball IQ vs. Kalshi forecast comparisons**

Data was collected from multiple basketball analytics and prediction sources:

- ESPN
- Sports Reference
- KenPom
- Box Plus/Minus (BPM)
- Betting odds providers
- Kalshi prediction markets

## Methodology

The research pipeline consisted of three major stages:

### 1. Data Collection

Automated data acquisition pipelines were developed to collect basketball statistics, prediction probabilities, and game outcomes.

Tools and methods used:

- Python
- Selenium
- Beautiful Soup
- API integrations
- Automated web scraping workflows

Collected data included:

- Historical NCAA game results
- Team performance statistics
- Advanced basketball metrics
- Betting market information
- Kalshi prediction probabilities

### 2. Data Processing

Raw datasets from different sources were cleaned, validated, and integrated through:

- Team-name standardisation
- Dataset reconciliation
- Missing data handling
- Feature preparation
- Outcome verification

The processed datasets were structured for statistical comparison and forecasting evaluation.

### 3. Forecast Evaluation

Prediction performance was evaluated using:

- Overall prediction accuracy
- Confidence threshold analysis
- Calibration performance
- Confidence group reliability
- Venue-related bias analysis
- Statistical significance testing

## Results

| Forecast Source | Accuracy |
|---|---:|
| Basketball IQ Statistical Model | **70.1%** |
| Kalshi Prediction Market | **68.6%** |

Basketball IQ achieved higher prediction accuracy than Kalshi across the evaluated games.

The findings suggest that statistical forecasting approaches can provide competitive or improved predictions compared with market-based probability estimates.

## My Contribution

I developed the data acquisition and analytical infrastructure supporting the Basketball IQ research pipeline.

My responsibilities included:

- Designed and implemented automated data collection pipelines using Selenium, Beautiful Soup, and API integrations.
- Collected basketball data from ESPN, Sports Reference, KenPom, BPM, betting odds providers, and Kalshi prediction markets.
- Built scraping workflows to gather historical games, team statistics, advanced metrics, and prediction probabilities.
- Cleaned and validated large datasets by resolving team-name inconsistencies and formatting differences across sources.
- Integrated datasets from multiple sources into a unified research database.
- Prepared validated datasets used for statistical analysis and Basketball IQ vs. Kalshi forecasting comparisons.

## Repository Structure

```

Basketball-IQ/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── data/
│   ├── raw/
│   │   ├── basketball_iq_dataset.xlsx
│   │   ├── cbb_results_fixed_date.csv
│   │   └── bpi_clean_final.csv
│   │
│   └── processed/
│       └── unmatched_teams.csv
│
├── src/
│   │
│   ├── data_collection/
│   │   ├── odds_api_collector.py
│   │   ├── sports_reference_scraper.py
│   │   ├── espn_schedule_collector.py
│   │   ├── kenpom_stats_scraper.py
│   │   ├── bpm_data_scraper.py
│   │   └── kalshi_data_scraper.py
│   │
│   ├── preprocessing/
│   │   ├── dataset_cleaning.py
│   │   ├── team_name_mapping.py
│   │   ├── bpm_team_mapping.py
│   │   └── dataset_merging.py
│   │
│   ├── modelling/
│   │   ├── prediction_dataset_builder.py
│   │   └── game_result_merger.py
│   │
│   ├── analysis/
│   │   ├── confidence_threshold_analysis.py
│   │   ├── kalshi_sensitivity_analysis.py
│   │   ├── baseline_prediction_analysis.py
│   │   └── kalshi_accuracy_analysis.py
│   │
│   └── integrations/
│       └── khalsi_connection.py
│
└── papers/
└── basketball_iq_kalshi_comparison_paper.pdf

```

## Technologies Used

### Programming & Data Processing

- Python
- Pandas
- NumPy

### Data Collection

- Selenium
- Beautiful Soup
- APIs
- Web scraping pipelines

### Statistical Analysis

- Prediction accuracy evaluation
- Confidence calibration analysis
- Sensitivity analysis
- Comparative forecasting evaluation

## Future Improvements

Potential future improvements include:

- Expanding analysis across multiple NCAA basketball seasons
- Incorporating machine learning forecasting models
- Developing real-time prediction pipelines
- Improving probability calibration methods
- Comparing additional prediction markets
- Building interactive analytics dashboards

## Research Paper

The complete research analysis is available in:

```

papers/basketball_iq_kalshi_comparison_paper.pdf

```

## License

This project is released under the MIT License.
```

