from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = []

# student class with attributes name and age
class Student(BaseModel):
    name: str
    age: int

# register a new student 
@app.post("/students")
def add_student(student: Student):
    students.append(student) # each student instance will be append to studnets list
    return{
        "message" : "Student initialized",
        "data" : student
    }


# an existing student's info will be updated on the basis of the roll no. which is basically index of the list(students) starting from 0
@app.put("/students/{roll}")

def update_student(roll: int, student: Student, notify: bool= False):

    if roll < len(students):
        # roll is basically index that cannot be greater than length of list. Additionally, it will always be unique
        students[roll] = student 

        return{
            "Message" : "Student data updated!",
            "Notify" : notify,
            "data" : student
        }
    return {"error" : "student not found"}

@app.get("/students")
def display():
    return students


