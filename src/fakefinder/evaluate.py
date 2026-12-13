"""Scoring models and the generalization experiment (objectives O3 and O4)."""
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (accuracy_score, f1_score, precision_score,
                             recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split

from .models import SEED, make_models
from .data import LABEL


def split(df, features, test_size=0.2):
    X, y = df[features], df[LABEL]
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=SEED)


def scores(model, X_test, y_test):
    proba = model.predict_proba(X_test)[:, 1]
    pred = (proba >= 0.5).astype(int)
    return {
        "accuracy": accuracy_score(y_test, pred),
        "precision": precision_score(y_test, pred, zero_division=0),
        "recall": recall_score(y_test, pred, zero_division=0),
        "f1": f1_score(y_test, pred, zero_division=0),
        "roc_auc": roc_auc_score(y_test, proba),
    }


def compare_models(df, features, use_smote=True, cv_folds=5):
    """Train all five models; report test-set scores and cross-validated F1."""
    X_tr, X_te, y_tr, y_te = split(df, features)
    cv = StratifiedKFold(n_splits=cv_folds, shuffle=True, random_state=SEED)
    rows, fitted = [], {}
    for name, model in make_models(use_smote).items():
        cv_f1 = cross_val_score(clone(model), X_tr, y_tr, cv=cv, scoring="f1")
        model.fit(X_tr, y_tr)
        fitted[name] = model
        rows.append({"model": name, **scores(model, X_te, y_te),
                     "cv_f1_mean": cv_f1.mean(), "cv_f1_std": cv_f1.std()})
    return pd.DataFrame(rows), fitted, (X_tr, X_te, y_tr, y_te)


def generalization_experiment(global_df, indian_df, features, model_name="XGBoost"):
    """Setups A, B and C from the proposal, all tested on the same Indian accounts.

    A: train on global data only
    B: train on Indian data only
    C: train on global + Indian data
    """
    ind_tr, ind_te = train_test_split(indian_df, test_size=0.3, stratify=indian_df[LABEL],
                                      random_state=SEED)
    setups = {
        "A: global only": global_df,
        "B: Indian only": ind_tr,
        "C: global + Indian": pd.concat([global_df, ind_tr], ignore_index=True),
    }
    rows = []
    for name, train in setups.items():
        model = make_models()[model_name]
        model.fit(train[features], train[LABEL])
        rows.append({"setup": name, "train_rows": len(train),
                     **scores(model, ind_te[features], ind_te[LABEL])})
    return pd.DataFrame(rows)
