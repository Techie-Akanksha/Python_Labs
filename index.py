from fastapi import FastAPI
from pydantic import BaseModel, fields

app = FastAPI()

class CarLoan(BaseModel):
    applicant_name: str
    applicant_income: float
    applicant_age: int = fields.Field(..., gt=18, description="Applicant must be older than 18 years")
    loan_amount: float
    applicant_credit_score: int = fields.Field(..., ge=300, le=850, description="Credit score must be between 300 and 850")
    employment_year: int

@app.post("/car-loan")
def process_car_loan(loan: CarLoan):

    if loan.applicant_income > 20000 and loan.employment_year > 2 and loan.applicant_credit_score > 600 and loan.applicant_age > 18:
        status = "approved"
    else:
        status = "denied"
    
    return {"status": status,
            "message": f"Congratulations {loan.applicant_name}, your loan application for ${loan.loan_amount} has been {status}."}