from fastapi import FastAPI
from app.models import CustomerData
from app.rules import compute_risk
from app.logger import logger

app = FastAPI(title="Churn Risk API")

@app.post("/predict-risk")
def predict_risk(data: CustomerData):
    logger.info(f"Received request: {data}")
    
    risk = compute_risk(data)
    
    logger.info(f"Predicted risk: {risk}")
    
    return {"risk": risk}