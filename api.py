import pickle
import numpy as np
from pydantic import BaseModel, Field
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse


with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

app = FastAPI(title="Diabetes Classification")
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

templates = Jinja2Templates(directory="templates")

class Input_X(BaseModel):
    glucose: int = Field(..., title="Glousce")
    bloodpressure: int = Field(..., title="Blood Pressure")
    insulin: int = Field(..., title="Insulin")
    bmi: float = Field(..., title="BMI")
    diabetespedigreefunction: float = Field(..., title="DPF")
    age: int = Field(..., title="Age")


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    # return {"Message": "Hello in the Diabetes Classification App"}
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/predict")
async def  predict(X: Input_X):
    X = np.array([[
        X.glucose,
        X.bloodpressure,
        X.insulin,
        X.bmi,
        X.diabetespedigreefunction,
        X.age
    ]])
    
    prediction = model.predict(X)[0]
    if prediction == 0:
        return {"Message": "No Diabetes, You are Safe ❤️", "Prediction": int(prediction)}
    elif prediction == 1:
        return {"Message": "Diabetec, Please Take Care ⚠️", "Prediction": int(prediction)}
