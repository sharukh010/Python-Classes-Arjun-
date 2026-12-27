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

def get_student_report(student,total,average,grade): 
    report = (
    f"""
        ==================================
           Trida Pro School of Olympaid
        ==================================
                  STUDENT REPORT 
        ==================================
        ID: {student["id"]}
        Name: {student["name"]}
        Gender: {student["gender"]}
        Age: {student["age"]}
        ----------------------------------
        Subject Marks: 
        Maths            : {student["marks"]["Math"]}
        English          : {student["marks"]["English"]}
        Chemistry        : {student["marks"]["Chemistry"]}
        Physics          : {student["marks"]["Physics"]}
        Computer Science : {student["marks"]["Computer Science"]}
        ------------------------------------
        Summary: 
        Total Marks      :  {total}
        Average Marks    :  {average}
        Grade            :  {grade}
        Result           : {"PASSED" if student["passed"] else "FAILED"}
        ======================================
    """)
    return report
def print_students(): 
    for student in students: 
        print_student(student)
        print("="*20)

def get_student(student_id: int)->(dict | None):
    for student in students: 
        if student["id"] == student_id: 
            return student 
    return None 

def get_student_marks(student): 
    total = 0 
    average_marks = 0 
    num_subjects = 5  
    for subject in student["marks"]: 
        total += student["marks"][subject]
    average_marks = total / num_subjects
    return total, average_marks

def get_student_grade(student)->str:
    _,average = get_student_marks(student)
    if average <= 100 and average >= 90: 
        return "A+"
    elif average >= 80: 
        return "A"
    elif average >= 70: 
        return "B"
    elif average >= 60: 
        return "C"
    elif average >= 50: 
        return "D"
    else: 
        return "F"

def get_max_average(): 
    averages = [] 
    for student in students: 
        _,average = get_student_marks(student)
        if student["passed"]: 
            averages.append(average)
    return max(averages)

def get_toppers(): 
    max_average = get_max_average()
    toppers = [] 
    for student in students: 
        _,average = get_student_marks(student)
        if average == max_average and student["passed"]: 
            toppers.append(student)
    return toppers 

def get_subject_stat(subject: str): 
    marks = [] 
    pass_count = 0 
    fail_count = 0 
    for student in students: 
        marks.append(student["marks"][subject])
        if student["marks"][subject] > 35: 
            pass_count += 1 
        else: 
            fail_count += 1 
    max_marks = max(marks)
    min_marks = min(marks)
    average_marks = sum(marks)/len(marks)
    stat = {
        "highest_marks":max_marks,
        "lowest_marks":min_marks,
        "average_marks":average_marks,
        "pass_count":pass_count,
        "fail_count":fail_count,
    }
    return stat 
MENU = """====================================
       STUDENT MANAGEMENT SYSTEM
====================================

1. Add Student
2. View All Students
3. Search Student
4. Update Student Details
5. Delete Student
6. Update Student Marks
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
        },
        "passed": True,
    },
    {
        "id":2,
        "name":"Bob",
        "age":14,
        "gender":"male",
        "marks":{
            "Math":65,
            "English":70,
            "Chemistry":25,
            "Physics":90,
            "Computer Science":95,
        },
        "passed":False,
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
            # any(list)->returns true if any value is true 
            # all(list)->returns true only when all of them are true 
            passed = all([value >35 for value in marks.values()])
            student = {
                "id":next_id,
                "name":name,
                "age":age,
                "gender":gender,
                "marks":marks.copy(),
                "passed":passed,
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
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found..")
            else: 
                print("1.Name\n2.Age\n3.Gender")
                sub_choice = int(input("Choose an option to edit: "))
                match sub_choice: 
                    case 1: 
                        name = input("Name: ") 
                        student["name"] = name 
                        print("Name updated..")
                    case 2: 
                        age = int(input("Age: "))
                        student["age"] = age 
                        print("Age updated..")
                    case 3: 
                        gender = input("Gender: ")
                        student["gender"] = gender 
                        print("Gender updated..")
                    case _: 
                        print("Invalid choice, Try again..")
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
            print("Update Student marks: ")
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found...")
            else: 
                for i,subject in enumerate(SUBJECTS):
                    print(f"{i+1}. {subject}")
                sub_choice = int(input("Choose the subject: "))
                if sub_choice >= 1 and sub_choice <= 5: 
                    subject = SUBJECTS[sub_choice-1]
                    print(f"Enter {SUBJECTS[sub_choice-1]} marks: ")
                    new_marks = int(input("Marks: "))
                    if new_marks >= 0 and new_marks <= 100: 
                        student["marks"][subject] = new_marks 
                        print("Marks updated..")
                    else: 
                        print("Invalid marks..")
                else: 
                    print("Invalid subject ID...")


        case 7: 
            print("Calculate Student Grade: ")
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found..")
            else: 
                print(f"Grade: {get_student_grade(student)}")
        case 8: 
            print("Display Class Performance: ")
            registered_students = len(students) # number of registered students 
            passed_students = sum([student["passed"] for student in students])
            """
            sum = 0 
            for student in students: 
                sum += student["passed"]
            """
            failed_students = registered_students - passed_students
            class_total = sum([get_student_marks(student)[1] for student in students])
            class_average = class_total / registered_students 
            max_average = -1 
            min_average = 101 
            for student in students: 
                _,average = get_student_marks(student)
                if average > max_average: 
                    max_average = average 
                if average < min_average: 
                    min_average = average 
            print(f"Registered Students count: {registered_students}")
            print(f"Number of Passed Students: {passed_students}")
            print(f"Number of failed Students: {failed_students}")
            print(f"Overall class average: {class_average}")
            print(f"Highest average: {max_average}")
            print(f"Lowest average: {min_average}")
        case 9: 
            print("Display Topper: ")
            toppers = get_toppers()
            for topper in toppers: 
                print_student(topper)
                print("-"*30)
        case 10: 
            print("Display Subject Stats: ")
            for subject in SUBJECTS: 
                print(f"Subject Name: {subject}")
                stats = get_subject_stat(subject)
                print(f"Highest Marks: {stats["highest_marks"]}")
                print(f"Lowest Marks: {stats["lowest_marks"]}")
                print(f"Average Marks: {stats["average_marks"]}")
                print(f"Number of students passed: {stats["pass_count"]}")
                print(f"Number of students failed: {stats["fail_count"]}")
                print("-"*30)
        case 11: 
            print("Generate Student Report: ")
            # - Student information.
            # - Subject-wise marks.
            # - Total marks.
            # - Average marks.
            # - Grade.
            # - Pass/fail status.
            student_id = int(input("ID: "))
            student = get_student(student_id)
            if student is None: 
                print("Student not found..")
            else: 
                total,average = get_student_marks(student)
                grade = get_student_grade(student)
                report = get_student_report(student,total,average,grade)
                print(report)
        case 12: 
            print("Exiting..")
            break 
        case _: 
            print("Invalid choice.Try again.")
    sub_choice = input("Do you want to continue? [y/n] : ")
    if sub_choice == "n": 
        break 
    else: 
        continue 