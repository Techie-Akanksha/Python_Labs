from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class LoanApplication(BaseModel):
    applicant_name: str
    applicant_income: float
    loan_amount: float
    employment_year: int

@app.post("/loan-application")
def process_loan_application(application: LoanApplication):

    if application.applicant_income > 10000 and application.employment_year > 2:
        status = "approved"
    else:
        status = "denied"
    
    return {"status": status,
        "message": f"Congratulations {application.applicant_name}, your loan application for ${application.loan_amount} has been {status}."}