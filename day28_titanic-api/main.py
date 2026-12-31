from pathlib import Path
from typing import Literal
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
base_dir = Path(__file__).parent if "__file__" in globals() else Path.cwd()
model = joblib.load(base_dir / "titanic_model.joblib")  # load once then reuse it manytimes

class Passenger(BaseModel):
    pclass: Literal[1, 2, 3]
    sex: Literal['male','female']
    age: int = Field(ge=0)
    sibsp: int = Field(ge=0)
    parch: int=Field(ge=0)
    fare: float = Field(ge=0)
    embarked: Literal["S","Q","C"]

@app.get("/health")
def health():
    return 'status : good'

@app.post("/predict")
def predict(passenger: Passenger):
    probability = float(model.predict_proba(pd.DataFrame([passenger.model_dump()]))[0][1])
    return{"survived": probability >= 0.5, "probability": round(probability,2)}

@app.post("/predict-batch")
def predict_batch(passengers: list[Passenger]):
    if not passengers:
        return{"count": 0, "predictions": [], "probabilities": []}

    rows = [passenger.model_dump() for passenger in passengers]
    df = pd.DataFrame(rows)

    predictions=model.predict(df).tolist()
    probabilities=model.predict_proba(df)[:, 1].round(2).tolist()
    print("dataset\n\n",df)
    return{
        "count": len(predictions),
        "predictions": predictions,
        "probabilities": probabilities,
    }