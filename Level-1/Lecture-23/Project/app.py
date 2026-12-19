def add_student(student: dict):
    students.append(student)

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

students = [] # storage for all the students 
next_id = 1 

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
            add_student(student)
            print(f"Student with id {student["id"]} is added")

        case 2: 
            print("All Students: ")
        case 3: 
            print("Search Student: ")
        case 4: 
            print("Update Student Details: ")
        case 5: 
            print("Delete Student: ")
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