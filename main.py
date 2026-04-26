from fastapi import FastAPI, Form, UploadFile, File
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Student Assignment API")

# -------------------------
# Temporary storage
# -------------------------
students = []
teachers = []
assignments = []

# -------------------------
# Models
# -------------------------
class Student(BaseModel):
    name: str
    email: str

class Teacher(BaseModel):
    name: str
    email: str

class Assignment(BaseModel):
    id: int
    student_name: str
    subject: str
    description: str
    filename: str
    comments: List[str] = []

# -------------------------
# Register Student
# -------------------------
@app.post("/students/")
def register_student(student: Student):
    students.append(student)
    return {"message": f"{student.name} added"}

# -------------------------
# Register Teacher
# -------------------------
@app.post("/teachers/")
def register_teacher(teacher: Teacher):
    teachers.append(teacher)
    return {"message": f"{teacher.name} added"}

# -------------------------
# Submit Assignment
# -------------------------
@app.post("/assignments/")
async def submit_assignment(
    student_name: str = Form(...),
    subject: str = Form(...),
    description: str = Form(...),
    file: UploadFile = File(...)
):
    new_id = len(assignments) + 1

    assignment = Assignment(
        id=new_id,
        student_name=student_name,
        subject=subject,
        description=description,
        filename=file.filename,
        comments=[]
    )

    assignments.append(assignment)

    return {"message": "Assignment submitted", "id": new_id}

# -------------------------
# Get all assignments
# -------------------------
@app.get("/assignments/")
def get_assignments():
    return assignments

# -------------------------
# Get assignments by student
# -------------------------
@app.get("/students/{name}/assignments/")
def get_student_assignments(name: str):
    return [a for a in assignments if a.student_name == name]

# -------------------------
# Add comment
# -------------------------
@app.post("/assignments/{assignment_id}/comment")
def add_comment(
    assignment_id: int,
    teacher_name: str = Form(...),
    comment: str = Form(...)
):
    for a in assignments:
        if a.id == assignment_id:
            a.comments.append(f"{teacher_name}: {comment}")
            return {"message": "Comment added"}

    return {"error": "Assignment not found"}