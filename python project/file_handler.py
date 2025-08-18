import os

FILE_NAME = "students.txt"

def save_student(student):
    with open(FILE_NAME, "a") as f:
        f.write(str(student) + "\n")

def read_students():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return f.readlines()

def delete_student(roll):
    students = read_students()
    with open(FILE_NAME, "w") as f:
        for stu in students:
            if not stu.startswith(str(roll) + ","):
                f.write(stu)
