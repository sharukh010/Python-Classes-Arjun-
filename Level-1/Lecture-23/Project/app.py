def add_student(student: dict):
    students.append(student)

def print_student(student: dict): 
    for key in student: 
        if key != "marks": 
            print(f"{key.title()}: {student[key]}")
        else: 
            print("Marks: ")
            for subject in student["marks"]: 
                print(f"{subject.title()}: {student["marks"][subject]}")

def print_students(): 
    for student in students: 
        print_student(student)
        print("="*20)

def get_student(student_id: int)->(dict | None):
    for student in students: 
        if student["id"] == student_id: 
            return student 
    return None 
 
MENU = """====================================
       STUDENT MANAGEMENT SYSTEM
====================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student Details
5. Delete Student
6. Enter Student Marks
7. Calculate Student Grade
8. Display Class Performance
9. Display Topper
10. Display Subject Statistics
11. Generate Student Report
12. Exit"""

SUBJECTS = ("Math","English","Chemistry","Physics","Computer Science")

students = [
    {
        "id":1,
        "name":"Alex",
        "age":14,
        "gender":"male",
        "marks":{
            "Math":55,
            "English":60,
            "Chemistry":65,
            "Physics":70,
            "Computer Science":75,
        }
    },
    {
        "id":2,
        "name":"Bob",
        "age":14,
        "gender":"male",
        "marks":{
            "Math":65,
            "English":70,
            "Chemistry":85,
            "Physics":90,
            "Computer Science":95,
        }
    }
] # storage for all the students 
next_id = 3 

while True: 
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Adding a Student...")
            name = input("Name: ")
            age = int(input("Age: "))
            gender = input("Gender: ")
            marks = {} 
            for subject in SUBJECTS: 
                m = int(input(f"Enter {subject} Marks: "))
                marks[subject] = m 
            student = {
                "id":next_id,
                "name":name,
                "age":age,
                "gender":gender,
                "marks":marks.copy(),
            }
            next_id += 1 
            add_student(student)
            print(f"Student with id {student["id"]} is added")

        case 2: 
            print("All Students: ")
            print_students()
        case 3: 
            print("Search Student: ")
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found..")
            else: 
                print_student(student)
        case 4: 
            print("Update Student Details: ")
        case 5: 
            print("Delete Student: ")
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found...")
            else: 
                students.remove(student)
                print("Student deleted...")
        case 6: 
            print("Enter Student marks: ")
        case 7: 
            print("Calculate Student Grade: ")
        case 8: 
            print("Display Class Performance: ")
        case 9: 
            print("Display Topper: ")
        case 10: 
            print("Display Subject Stats: ")
        case 11: 
            print("Generate Student Report: ")
        case 12: 
            print("Exiting..")
            break 
        case _: 
            print("Invalid choice.Try again.")