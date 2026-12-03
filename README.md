# Mini-Project 1: Neuroscience Data Analysis with Python

```
MiniProject_1/
├── main.py                   runs both notebooks
├── Q1_neural_spikes.ipynb    spike models, analysis, tests, realizations
├── Q2_laptop_analysis.ipynb  audit, cleaning, questions, outliers, report
├── laptop-price-dataset.csv
├── figures/                  created by the notebooks
├── requirements.txt
└── AI_USAGE.md
```

## Run
```
pip install -r requirements.txt
python main.py
```
Or open each notebook and use *Restart & Run All*. All random seeds are fixed.

## Summary
- **Q1:** regular, irregular (Poisson-like with a 2 ms refractory period) and bursting neurons, all at about 10 Hz. Mean rate cannot separate them; ISI CV and the fraction of ISIs under 10 ms can.
- **Q2:** RAM is strongly associated with price (r = 0.74). The effect per RAM doubling drops from +90% to +26% when other features are included. No outliers were removed. This is not a causal analysis.
