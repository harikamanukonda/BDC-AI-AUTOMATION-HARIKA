from fastapi import FastAPI, Request
from pydantic import BaseModel
from lead_classifier import classify_lead

app = FastAPI()

class Inquiry(BaseModel):
    message: str

@app.post("/classify")
async def classify(inquiry: Inquiry):
    result = classify_lead(inquiry.message)
    return result
