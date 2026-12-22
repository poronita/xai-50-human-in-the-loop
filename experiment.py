"""Spend a fixed review budget three ways and compare the errors left over."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

SEED = 227


def errors_after_review(wrong, order, budget):
    left = wrong.copy()
    left[order[:budget]] = False  # reviewed cases get fixed
    return float(left.mean())


def run():
    X, y = make_classification(6000, n_informative=6, flip_y=0.05, class_sep=0.8, random_state=SEED)
    Xtr, Xte, ytr, yte = train_test_split(X, y, random_state=SEED)
    m = LogisticRegression(max_iter=2000).fit(Xtr, ytr)
    p = m.predict_proba(Xte)[:, 1]
    wrong = m.predict(Xte) != yte
    orders = {"least confident first": np.argsort(np.abs(p - 0.5)),
              "random": np.random.default_rng(SEED).permutation(len(p)),
              "most confident first": np.argsort(-np.abs(p - 0.5))}
    rows = []
    for share in (0.05, 0.1, 0.2, 0.4):
        k = int(share * len(p))
        rows.append({"reviewed": share, **{n: errors_after_review(wrong, o, k) for n, o in orders.items()}})
    table = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(7, 4))
    table.set_index("reviewed").plot(ax=ax, marker="o")
    ax.set_ylabel("error rate left")
    return table, fig


if __name__ == "__main__":
    from report import save

    save(*run())
