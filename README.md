# FakeFinder

**Explainable machine learning for detecting fake Instagram accounts, with a focus on India.**

FakeFinder looks only at an account's public profile numbers (posts, followers, following, username, bio) and predicts whether the account is real or fake. It also explains each prediction with SHAP. Existing detectors were built on non-Indian data, so the project's research question is how well they work on Indian accounts, and how much Indian data helps.

Course project: Artificial Intelligence and Machine Learning, Digital Assignment.

Team: Nishtha Neelabh (25BCE5549), Member 2, Member 3.

## Status

| Part | Status |
|---|---|
| Data pipeline for the public InstaFake dataset | Done |
| Feature engineering (ratios, log counts, username digit share) | Done |
| Five models with SMOTE: LR, Decision Tree, Random Forest, XGBoost, MLP | Done |
| Evaluation: test split + 5-fold cross-validation, ablations | Done |
| SHAP explanations: global summary and per-account case studies | Done |
| Hyperparameter tuning (RF, XGBoost) | Done |
| Web app prototype (Streamlit) | Done |
| Indian dataset: 400 accounts via screenshots (O1) | In progress: sheet and guide ready |
| India-specific features (O2) | Code ready, waiting on Indian data |
| Generalization experiment A/B/C (O4) | Code ready and tested, waiting on Indian data |

## Results so far (InstaFake, 1,194 accounts, 200 fake)

Test set = 20% of accounts (239 accounts, 40 fake). CV F1 = mean of 5-fold cross-validation on the training part.

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | CV F1 |
|---|---|---|---|---|---|---|
| Random Forest | 0.983 | 0.974 | 0.925 | **0.949** | 0.994 | 0.890 ± 0.034 |
| XGBoost | 0.975 | 0.947 | 0.900 | 0.923 | **0.995** | **0.897** ± 0.037 |
| Logistic Regression | 0.975 | 0.947 | 0.900 | 0.923 | 0.974 | 0.874 ± 0.043 |
| Decision Tree | 0.962 | 0.878 | 0.900 | 0.889 | 0.906 | 0.832 ± 0.032 |
| MLP | 0.946 | 0.800 | 0.900 | 0.847 | 0.969 | 0.843 ± 0.058 |

- The **followers/following ratio** is the strongest signal (SHAP).
- The derived ratio features raised F1 for 4 of 5 models.
- SMOTE raised recall (fakes caught) for 4 of 5 models.
- The test set has only 40 fakes, so one or two accounts move F1 noticeably. The cross-validated F1 (0.83-0.90) is the more reliable figure.

Charts are in `results/figures/`.

### Review 3 additions

- **Hyperparameter tuning** (40-trial randomized search, 5-fold CV): Random Forest CV F1 0.890 → 0.895, XGBoost 0.897 → 0.905. The tuned XGBoost is the best by cross-validation, so the web app uses it. Test-set F1 is 0.909 and ROC-AUC 0.994. The small test set explains why its test F1 sits below the untuned Random Forest.
- **SHAP case studies** (`results/figures/case_*.png`): a caught fake, a missed fake and a wrongly flagged real account, each with the features that drove the decision.
- **Indian-feature test** (O2) and **A/B/C generalization experiment** (O4) run automatically once Indian labels exist.

Run them with `python scripts/review3_extras.py` after `run_experiments.py`.

## Project website

`docs/index.html` is the project's website, with a live account checker that runs in the browser. To publish it on GitHub Pages: repo **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/docs` → Save**. After a minute it is live at https://nishthaneelabh.github.io/fakefinder/.

## What's left for the team

See [NEXT_STEPS.md](NEXT_STEPS.md): collect the Indian labels, upload them, re-run the notebook, and fill the paper draft in `reports/`.

## Run it

**Google Colab (easiest):** open `notebooks/FakeFinder_Review2.ipynb` in Colab and choose Runtime > Run all.

**On your computer:**

```bash
git clone https://github.com/nishthaneelabh/fakefinder.git
cd fakefinder
pip install -r requirements.txt
python scripts/run_experiments.py      # downloads InstaFake, trains, saves results/ and models/
streamlit run app/streamlit_app.py     # opens the web app
```

## Project structure

```
src/fakefinder/
  data.py        load InstaFake and the Indian dataset; labeller agreement (Cohen's kappa)
  features.py    derived features and feature sets
  models.py      the five models, each in a SMOTE pipeline
  evaluate.py    scoring, cross-validation, generalization experiment (A/B/C)
scripts/run_experiments.py   runs the main experiments and saves tables and charts
scripts/review3_extras.py    tuning, SHAP case studies, Indian-feature test
app/streamlit_app.py         web app prototype
docs/index.html              project website (GitHub Pages)
notebooks/                   Colab notebook for the review
data/indian/                 template and labelling guide for the Indian dataset
results/                     metrics (CSV, JSON) and figures
reports/                     progress reports and paper draft
docs/                        review presentations
```

## Data and ethics

- **InstaFake** (Akyon & Kalfaoglu, 2019) is downloaded from [its GitHub repository](https://github.com/fcakyon/instafake-dataset) when the script runs. It is not copied into this repo.
- **Indian dataset:** public profiles only, numbers typed by hand, no scraping and no Instagram API. Real usernames are never stored; accounts are `IN_0001`, `IN_0002` and so on. See `data/indian/LABELLING_GUIDE.md`.
- The model gives a probability with reasons, not a final judgement.
