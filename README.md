# TabLLM Serialization Benchmark

**Paper:** https://doi.org/10.5281/zenodo.19342593

This repository contains the code and results for the paper:
"Does Serialization Format Affect LLM Performance on Tabular 
Classification? A Benchmarking Study"

**Author:** Samiksha Khandelwal  
**Institution:** Dayananda Sagar College of Engineering  
**Year:** 2026

## Project Structure
- `notebooks/` — Jupyter notebooks for EDA, baselines, serialization, LLM inference, analysis
- `src/` — Serialization functions
- `figures/` — Result charts
- `paper/` — Final paper PDF
- `data/` — Datasets and results (not tracked in git)

## Results Summary
| Dataset | Best LLM Format | Best LLM F1 | Best Baseline F1 |
|---|---|---|---|
| Adult Income | Markdown | 0.739 | 0.869 (XGBoost) |
| Heart Disease | JSON | 0.592 | 0.847 (Logistic Regression) |
| Bank Marketing | All formats | 0.809 | 0.853 (Logistic Regression) |

## How to Reproduce
```bash
pip install -r requirements.txt
jupyter notebook
```