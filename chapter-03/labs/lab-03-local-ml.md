# Lab 3.1 — Train and evaluate a small ML model locally

**Goal:** experience the basic supervised-learning lifecycle before moving to managed AWS services.

## Prerequisites
Python 3.10+ and repository dependencies.

## Run
```bash
python -m pip install scikit-learn
python chapter-03/examples/local_classification_demo.py
```

## Explore
- Change the test split and random seed.
- Compare Logistic Regression with a Decision Tree.
- Record accuracy and per-class precision/recall.
- Explain why a single accuracy score is not a complete model evaluation.

## Cost and data
Runs locally using the public Iris sample dataset. No AWS resources are created and no data is uploaded.
