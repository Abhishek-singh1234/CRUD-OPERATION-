from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class student(BaseModel):
    id:int
    name:str
    city:str

students:List[student] = []

@app.get("/")
def read_root():
    return {"message": "Welcome to student section"}

@app.get("/students")
def get_students():
    return students

@app.post("/students")
def add_students(student: student):
    students.append(student)
    return student
@app.put("/students/{student_id}")

def update_student(student_id: int,updated_student:student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index] = updated_student
            return update_student
    return{"error": "student not found"}


@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for index, student in enumerate(students):
        if student.id == student_id:
            deleted = students.pop(index)
            return deleted
    return {"error":"student not found"}






















