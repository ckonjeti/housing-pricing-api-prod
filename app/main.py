from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator
import pandas as pd
import numpy as np
import joblib
import os
import csv
import datetime
from typing import Literal

app = FastAPI()
model = joblib.load('model.pkl')

class HouseInput(BaseModel):
    area: int
    bedrooms: int
    bathrooms: int
    stories: int
    parking: int
    mainroad: Literal['yes', 'no']
    guestroom: Literal['yes', 'no']
    basement: Literal['yes', 'no']
    hotwaterheating: Literal['yes', 'no']
    airconditioning: Literal['yes', 'no']
    prefarea: Literal['yes', 'no']
    furnishingstatus: Literal['furnished', 'semi-furnished', 'unfurnished']

    @field_validator('area', 'bedrooms')
    def must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Must be a positive integer')
        return v
    @field_validator('mainroad', 'guestroom', 'basement', 'hotwaterheating', 'airconditioning', 'prefarea', 'furnishingstatus', mode='before')
    def str_cleaner(cls, v):
        return v.lower().strip()


@app.post("/predict")
def predict_price(house: HouseInput):
    input_data = pd.DataFrame([house.dict()])
    output = model.predict(input_data)

    log_entry = house.dict()
    log_entry['prediction'] = output
    log_entry['timestamp'] = datetime.datetime.now().isoformat()

    file_exists = os.path.isfile('logs/history.csv')

    os.makedirs('logs', exist_ok=True)

    with open('logs/history.csv', 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=log_entry.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(log_entry)

    return f'Predicted house price: {output}'
