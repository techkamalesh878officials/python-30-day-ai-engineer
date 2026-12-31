# Day 28: Titanic Survival API

A FastAPI app that predicts whether a Titanic passenger survived, using a tuned Random Forest pipeline.

## Files

| File | Purpose |
|---|---|
| `main.py` | The API |
| `train_model.py` | Trains the model and saves `titanic_model.joblib` |
| `titanic_model.joblib` | Saved model used by `main.py` |
| `test_api.py` | Calls `/health` and `/predict` on a running server |
| `requirements.txt` | Libraries |

## Run (Windows)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs. To run the test, use a second terminal: `python test_api.py`

## Endpoints

| Method | Path | Input | Output |
|---|---|---|---|
| GET | `/health` | none | status message |
| POST | `/predict` | one passenger | `survived`, `probability` |
| POST | `/predict-batch` | list of passengers | `count`, `predictions`, `probabilities` |

Example request for `/predict`:

```json
{"pclass": 1, "sex": "female", "age": 25, "sibsp": 0, "parch": 0, "fare": 80, "embarked": "S"}
```

Response:

```json
{"survived": true, "probability": 0.93}
```

## Model results (test set, 179 passengers)

| Metric | Value |
|---|---|
| Accuracy | 0.82 |
| Precision (survived) | 0.88 |
| Recall (survived) | 0.61 |

## Limitations

- The model misses many survivors (27 of 69 in the test set).
- `age` accepts whole numbers only.
- `/predict-batch` has no size limit yet.