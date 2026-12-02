
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management API")


# Pydantic model for validating student data
class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(ge=1, le=120)
    course: str


# Temporary database
students = {
    1: {"name": "Aarav", "age": 22, "course": "Python"},
    2: {"name": "Priya", "age": 23, "course": "FastAPI"},
}


# 1. Home route
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# 2. Get all students
@app.get("/students")
def get_students():
    return students


# 3. Get one student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# 4. Add a new student
@app.post("/students", status_code=201)
def create_student(student: Student):
    new_id = max(students.keys(), default=0) + 1

    students[new_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student_id": new_id,
        "student": students[new_id]
    }


# 5. Update a student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }


# 6. Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "student": deleted_student
    }


# 7. Search students by course
@app.get("/search")
def search_students(course: str = "Python"):
    results = {
        student_id: student
        for student_id, student in students.items()
        if student["course"].lower() == course.lower()
    }

    return {"results": results}
