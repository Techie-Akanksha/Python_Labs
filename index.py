from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Loan(BaseModel):
    name: str
    age: int
    loan_amount: float
    income: float

@app.post("/predict")
async def predict_loan(loan: Loan):
    # Here you would typically load your trained model and make a prediction
    # For demonstration purposes, we'll just return a dummy response
    prediction = "approved" if loan.income > 50000 and loan.age >= 18 else "denied"
    
    return {"name": loan.name, 
            "age": loan.age, 
            "loan_amount": loan.loan_amount, 
            "income": loan.income, 
            "prediction": prediction}