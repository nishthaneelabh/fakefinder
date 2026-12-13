# FakeFinder: Review 2 progress report

## Summary

The full machine learning pipeline is built and tested. Five models are trained and compared on the public InstaFake dataset, explanations work, and a web app prototype runs. The Indian dataset is the main remaining input. The code for it, including the generalization experiment, is written and tested, so results follow as soon as the labels are in.

## Progress against objectives

| Objective | Status |
|---|---|
| O1 Indian dataset (1,000+ accounts, kappa ≥ 0.7) | Template, guide and agreement code ready; collection under way |
| O2 India-specific features | Columns defined and loaded; evaluation waits on O1 |
| O3 Compare five models | **Done** on InstaFake |
| O4 Generalization experiment A/B/C | Code written and tested; waits on O1 |
| O5 SHAP explanations | First version done (global summary and per-account reasons in the app) |
| O6 Web app and paper | App prototype done; paper starts after O4 |

## Methodology implemented

1. **Data.** InstaFake fake/real set: 1,194 accounts (200 fake, 994 real), 8 profile features.
2. **Features.** The 8 raw features plus 6 derived ones: followers ÷ following, posts ÷ followers, share of digits in the username, and log of posts, followers and following.
3. **Split.** Stratified 80/20 train/test split (seed 42), plus 5-fold stratified cross-validation on the training part.
4. **Class imbalance.** Only 17% of accounts are fake, so SMOTE creates extra fake examples. It sits inside each model's pipeline, so it only ever sees training data.
5. **Models.** Logistic Regression, Decision Tree, Random Forest, XGBoost and a Multi-Layer Perceptron.
6. **Metrics.** Accuracy, precision, recall, F1 (main) and ROC-AUC.
7. **Explanations.** SHAP TreeExplainer on the best tree model.

## Results

| Model | F1 (test) | ROC-AUC | CV F1 |
|---|---|---|---|
| Random Forest | 0.949 | 0.994 | 0.890 ± 0.034 |
| XGBoost | 0.923 | 0.995 | 0.897 ± 0.037 |
| Logistic Regression | 0.923 | 0.974 | 0.874 ± 0.043 |
| Decision Tree | 0.889 | 0.906 | 0.832 ± 0.032 |
| MLP | 0.847 | 0.969 | 0.843 ± 0.058 |

**Ablations (F1 on the test set):**

| Model | Raw features + SMOTE | Raw + derived, no SMOTE | Raw + derived + SMOTE |
|---|---|---|---|
| Random Forest | 0.886 | 0.935 | 0.949 |
| XGBoost | 0.909 | 0.892 | 0.923 |
| Logistic Regression | 0.864 | 0.919 | 0.923 |
| Decision Tree | 0.843 | 0.895 | 0.889 |
| MLP | 0.861 | 0.911 | 0.847 |

What this shows:

- The derived ratio features help 4 of 5 models; Random Forest goes from 0.886 to 0.949.
- SMOTE raises recall (more fakes caught) for 4 of 5 models, but hurts the MLP's precision.
- SHAP ranks followers ÷ following as the strongest signal: fake accounts follow many and are followed by few.

## Challenges and how we handled them

| Challenge | What we did |
|---|---|
| Only 17% of accounts are fake | SMOTE inside the training pipeline; F1 instead of accuracy as the main score |
| Small test set (40 fakes) makes scores jumpy | Report 5-fold cross-validated F1 alongside the test score |
| Instagram forbids scraping | Manual collection of public profiles only, with a written labelling guide |
| Labels for Indian accounts are judgement calls | Two independent labellers, Cohen's kappa, and "unsure" rows dropped |
| The Kaggle dataset could not be added yet | Pipeline accepts any dataset with the same columns; Kaggle data is a planned addition |

## Planned improvements (Review 3)

1. Finish the Indian dataset and run the A/B/C generalization experiment.
2. Measure the effect of the India-specific features.
3. Tune hyperparameters for Random Forest and XGBoost with cross-validated search.
4. Add per-account SHAP plots for case studies of correctly and wrongly classified Indian accounts.
5. Polish the web app and write the paper.
