<img width="1920" height="1020" alt="Screenshot 2027-01-01 084831" src="https://github.com/user-attachments/assets/2fdd0b6b-4be1-459c-a4f2-7fbec1d1c024" /># Day 28: Titanic Survival API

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
<img width="1920" height="1020" alt="Screenshot 2027-01-01 084624" src="https://github.com/user-attachments/assets/55305e8f-029c-4692-a121-c5899ae31993" />
<img width="1920" height="1020" alt="Screenshot 2027-01-01 084711" src="https://github.com/user-attachments/assets/c5dd2a5e-26b8-4343-9e0a-3414894bf1f8" />
<img width="1920" height="1020" alt="Screenshot 2027-01-01 084831" src="https://github.com/user-attachments/assets/bd014d2d-45e4-4d7e-891a-99f9e5a11480" />
<img width="1920" height="1020" alt="Screenshot 2027-01-01 085109" src="https://github.com/user-attachments/assets/418eb6ba-522a-45d9-82dc-953d1ee50812" />
<img width="1920" height="1020" alt="Screenshot 2027-01-01 085136" src="https://github.com/user-attachments/assets/b5b3d13a-f446-4222-b267-c03830ab23c5" />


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
