# time-series-intelligence
A research-oriented platform for financial time series analysis, statistical forecasting, machine learning and AI-powered insights
# Time Series Forecasting & Intelligence Platform

An end-to-end data science research platform for exploring, analyzing, and forecasting financial time series, with an initial focus on the foreign exchange (Forex) market.

The project combines statistical analysis, classical forecasting methods, machine learning, and large language model (LLM) integration to investigate temporal patterns and generate interpretable research insights.

## Project Objectives

- Build a reproducible financial time series data pipeline.
- Explore trends, volatility, temporal patterns, and statistical properties.
- Apply statistical forecasting models such as ARIMA and exponential smoothing.
- Develop machine learning models for time series prediction.
- Evaluate forecasting performance using appropriate statistical metrics.
- Integrate foundation models to explain analytical findings and support research workflows.
- Explore deep learning architectures, including LSTMs and Transformers.

## Research Philosophy

**Research first, paper trading later.**

The initial focus is on rigorous data analysis, forecasting methodology, model evaluation, and reproducible experiments. Trading strategy research may be explored in a later phase using simulated environments.

This project is educational and research-oriented. It is not a financial advisory or automated investment system.

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | NumPy, Pandas |
| Statistical analysis | SciPy, Statsmodels |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine learning | Scikit-learn |
| Deep learning | To be introduced |
| Notebooks | JupyterLab |
| Testing | Pytest |
| AI integration | Foundation models and LLM APIs |

## Project Structure

```text
time-series-intelligence/
│
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
│
├── notebooks/
│
├── src/
│   ├── data/
│   ├── features/
│   ├── analysis/
│   ├── models/
│   ├── evaluation/
│   └── visualization/
│
├── tests/
├── configs/
├── docs/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/Felix-siekei/time-series-intelligence.git
cd time-series-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Launch JupyterLab

```bash
jupyter lab
```

## Planned Development Phases

- [ ] Phase 1: Project infrastructure and data acquisition.
- [ ] Phase 2: Exploratory time series analysis.
- [ ] Phase 3: Statistical forecasting.
- [ ] Phase 4: Machine learning forecasting.
- [ ] Phase 5: Deep learning experiments.
- [ ] Phase 6: LLM-powered research intelligence.
- [ ] Phase 7: Interactive platform and deployment.
- [ ] Phase 8: Paper trading research and strategy evaluation.

## Current Status

Project infrastructure and Python environment setup are underway. Data acquisition and initial exploratory analysis are the next development milestones.

## Author

**Felix Siekei**

GitHub: [Felix-siekei](https://github.com/Felix-siekei)