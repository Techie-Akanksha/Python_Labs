from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Marksubmission(BaseModel):
    student_id: int
    marks: int
    subject: str
students = {
    1 : {"name":"Akanksha", "Marks" : 98, "grade": "O"},
    2 : {"name":"Nikita", "Marks" : 83, "grade": "A+"},
    3 : {"name":"Pooja", "Marks" : 75, "grade": "A"},
    4 : {"name":"Prachi", "Marks" : 75, "grade": "A"}
}
@app.post("/submit_marks/")
def submit_marks(marksubmission: Marksubmission):
    #student excistence check
    if marksubmission.student_id not in students:  # Example student IDs
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Validate marks
    if marksubmission.marks < 0 or marksubmission.marks > 100:
        raise HTTPException(
            status_code=400,
            detail="Marks must be between 0 and 100"
        )

    if marksubmission.subject.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Subject cannot be empty"
        )
    try:
        students[marksubmission.student_id]["Marks"] = marksubmission.marks
        
        return {"message": "Marks submitted successfully", 
                    "student": students[marksubmission.student_id]['name'],
                    "marks": students[marksubmission.student_id]['Marks'],
                    "subject": marksubmission.subject}

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while submitting marks: {str(e)}"
        )