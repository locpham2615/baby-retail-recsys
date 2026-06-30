# Baby Retail Recommendation System

Two-stage recommendation pipeline: ALS candidate generation + LightGBM re-ranking.

## Results
- P@10: 0.1577 (all users) / 0.1858 (warm users)
- R@100 candidates: 0.7955

## Pipeline
1. `01_train_als.ipynb` — Train ALS, generate candidates
2. `02_build_features.ipynb` — Feature engineering (53 features)
3. `03_train_lightgbm.ipynb` — Train LightGBM, evaluate

## Tech Stack
Python, Polars, implicit (ALS), LightGBM