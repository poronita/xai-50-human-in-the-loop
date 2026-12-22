# Reviewers, queues and limited time

**Question:** If a person can review only some cases, which ones should they see?

## Result

![result](figure.png)

| reviewed | least confident first | random | most confident first |
|---|---|---|---|
| 0.05 | 0.3093 | 0.3207 | 0.3347 |
| 0.1 | 0.2813 | 0.3027 | 0.33 |
| 0.2 | 0.2353 | 0.274 | 0.322 |
| 0.4 | 0.1433 | 0.192 | 0.274 |

Sending the least confident cases to the reviewer removes the most errors at every budget.

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

The reviewer is simulated as always right, which no reviewer is.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
