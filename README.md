```markdown
# Basketball IQ vs. Kalshi: Evaluating Prediction Market Accuracy Against Statistical Models in College Basketball

## Overview

Basketball IQ is a college basketball analytics research project investigating whether statistical forecasting models can outperform market-based probability estimates.

The project compares Basketball IQ statistical forecasts against Kalshi prediction market probabilities across NCAA basketball games, analysing prediction accuracy, confidence calibration, and forecasting behaviour.

## Research Timeline

**December 2025 – March 2026**

## Research Question

Can statistical models built from basketball performance metrics produce more accurate predictions than prediction market probabilities?

## Dataset

The research analysed:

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

The project pipeline consisted of four main stages:

### 1. Data Collection

Automated data collection pipelines were developed to gather basketball statistics, market probabilities, and game outcomes.

Data sources included:

- ESPN game data
- Sports Reference historical results
- KenPom advanced statistics
- BPM statistics
- Betting odds data
- Kalshi prediction market forecasts

Tools used:

- Python
- Selenium
- Beautiful Soup
- APIs
- Web scraping workflows

### 2. Data Cleaning and Processing

Collected datasets were cleaned, validated, and prepared for analysis through:

- Team name standardisation
- Dataset reconciliation
- Data formatting
- Missing data handling
- Multi-source dataset merging

### 3. Forecast Evaluation

The processed datasets were used to evaluate prediction performance through:

- Overall accuracy comparison
- Confidence threshold analysis
- Calibration performance
- Confidence group reliability
- Venue-related bias analysis
- Statistical significance testing

### 4. Comparative Analysis

Basketball IQ statistical forecasts were compared against Kalshi market predictions to evaluate whether data-driven models could outperform prediction markets.

## Results

| Forecast Source | Accuracy |
|---|---:|
| Basketball IQ Statistical Model | **70.1%** |
| Kalshi Prediction Market | **68.6%** |

Basketball IQ achieved higher prediction accuracy than Kalshi across the evaluated NCAA basketball games.

The findings suggest that statistical forecasting approaches can provide competitive or improved predictions compared with market-based probability estimates.

## My Contribution

I developed the data acquisition and preparation infrastructure that supported the Basketball IQ research pipeline.

My responsibilities included:

- Designed and implemented automated data scraping pipelines for basketball statistics, prediction market data, and game information.
- Collected data from ESPN, Sports Reference, KenPom, BPM, betting odds providers, and Kalshi prediction markets.
- Built workflows to gather historical games, team statistics, advanced metrics, and prediction probabilities.
- Cleaned and standardised raw datasets by resolving team-name inconsistencies and formatting differences.
- Integrated datasets from multiple sources into structured research-ready formats.
- Validated collected data and prepared final datasets for statistical analysis and forecasting evaluation.
- Submitted cleaned and processed datasets for modelling, comparison, and further research analysis.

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
│   │   ├── betting_odds_collector.py
│   │   ├── sports_reference_game_collector.py
│   │   ├── espn_game_data_collector.py
│   │   ├── kenpom_team_statistics_collector.py
│   │   ├── bpm_statistics_collector.py
│   │   └── kalshi_market_forecast_collector.py
│   │
│   ├── preprocessing/
│   │   ├── basketball_data_cleaning.py
│   │   ├── team_name_mapping.py
│   │   ├── bpm_team_name_mapping.py
│   │   └── multi_source_dataset_merging.py
│   │
│   ├── prediction_pipeline/
│   │   ├── forecast_evaluation_dataset_builder.py
│   │   └── game_outcome_integration.py
│   │
│   ├── analysis/
│   │   ├── basketball_iq_baseline_analysis.py
│   │   ├── confidence_threshold_analysis.py
│   │   ├── kalshi_forecast_accuracy_analysis.py
│   │   └── kalshi_sensitivity_analysis.py
│   │
│   └── integrations/
│       └── kalshi_api_integration.py
│
├── papers/
│   └── kalshi_comparison_research_paper.pdf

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
- Automated scraping pipelines

### Analysis

- Statistical evaluation
- Forecast comparison
- Confidence analysis
- Sensitivity analysis
- Calibration evaluation

## Future Improvements

Potential future improvements include:

- Expanding analysis across multiple NCAA basketball seasons
- Incorporating machine learning forecasting models
- Developing real-time prediction pipelines
- Improving probability calibration techniques
- Comparing additional prediction markets
- Building interactive analytics dashboards

## Research Paper

The complete research analysis is available in:

```

papers/kalshi_comparison_research_paper.pdf

```

## License

This project is released under the MIT License.
```
