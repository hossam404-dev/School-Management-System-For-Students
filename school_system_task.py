students = []

subjects_by_grade = {
    # Primary (from 1st year to 3rd year)
    "1": ["Arabic", "English", "Mathematics", "Religious Education"],
    "2": ["Arabic", "English", "Mathematics", "Religious Education"],
    "3": ["Arabic", "English", "Mathematics", "Religious Education"],

    # Primary (from grade 4 to grade 6)
    "4": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],
    "5": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],
    "6": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],

    # Preparatory (from grade 7 to grade 9)
    "7": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],
    "8": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],
    "9": ["Arabic", "English", "Mathematics", "Science", "Social Studies", "Religious Education"],

    # Secondary (Grade 10 - merged year)
    "10": ["Arabic", "English", "Mathematics", "Integrated Science", "History", "Philosophy & Logic"],

    # Secondary Track: Grade 11-12 Scientific
    "11_scientific": ["Arabic", "English", "Mathematics", "Biology", "Chemistry", "Physics"],
    "12_scientific": ["Arabic", "English", "Mathematics", "Biology", "Chemistry", "Physics"],

    # Secondary Track: Grade 11-12 Literary
    "11_literary": ["Arabic", "English", "Mathematics", "History", "Geography", "Psychology"],
    "12_literary": ["Arabic", "English", "Mathematics", "History", "Geography", "Statistics"]
}

def choose_secondary_track():
    while True:
        track = input("Enter secondary track (scientific/literary): ").strip().lower()
        if track in ("scientific", "literary"):
            return track
        print("Invalid track. Try again.")

def input_grades(grade):
    grade = str(grade)
    if grade in ("11", "12"):
        track = choose_secondary_track()
        grade += f"_{track}"

    if grade not in subjects_by_grade:
        print("Invalid grade or track. No subjects found.")
        return {"Term 1": {}, "Term 2": {}}

    subjects = subjects_by_grade[grade]
    term_grades = {"Term 1": {}, "Term 2": {}}

    for term in term_grades:
        print(f"\n-- Entering grades for {term}")
        for subject in subjects:
            while True:
                val = input(f"Enter grade for {subject} (0-100): ").strip()
                if val.isdigit():
                    score = float(val)
                    if 0 <= score <= 100:
                        term_grades[term][subject] = score
                        break
                    else:
                        print("Grade must be between 0 and 100.")
                else:
                    print("Invalid input. Enter a number.")
    return term_grades

def calculate_average(grades):
    total = 0
    count = 0

    for term in grades:
        subjects = grades[term]
        for subject in subjects:
            score = subjects[subject]
            total += score
            count += 1

    if count > 0:
        average = total / count
        average = int(average * 100)
        average = average / 100.0

        return average
    else:
        return 0
    
def track_attendance():
    present = input("Was student present today? (y/n): ").strip().lower()
    return "Present" if present == "y" else "Absent"

def add_student():
    student = {
    "id": input("Enter student ID: ").strip(),
    "name": input("Enter student name: ").strip().title(),
    "gender": input("Enter gender (M/F): ").strip().upper(),
    "birth_date": input("Enter birth date (YYYY-MM-DD): ").strip(),
    "grade": input("Enter grade (1-12): ").strip(),
    "grades": {},       
    "average": 0.0,
    "attendance": []
    }
    student["grades"] = input_grades(student["grade"])
    student["average"] = calculate_average(student["grades"])
    students.append(student)
    print("Student added.\n")

def print_student_details(student):
    print("ID:", student["id"])
    print("Name:", student["name"])
    print("Gender:", student["gender"])
    print("Birth Date:", student["birth_date"])
    print("Grade:", student["grade"])
    print("Subjects and Grades:")

    for term in student["grades"]:
        print("  " + term + ":")
        subjects = student["grades"][term]
        for subject in subjects:
            score = subjects[subject]
            print("    " + subject + ": " + str(score))

    print("Average:", student["average"])

    if student["average"] >= 50:
        print("Status:  Passed")
    else:
        print("Status:  Failed")

    print("Attendance Records:", student["attendance"])
    print()

def search_student():
    print("1 - Search by ID")
    print("2 - Search by Name")
    ch = input("Choose: ").strip()
    found = False
    if ch == "1":
        sid = input("Enter ID: ").strip()
        for s in students:
            if s["id"] == sid:
                print_student_details(s)
                found = True
    elif ch == "2":
        name = input("Enter name: ").strip().lower()
        for s in students:
            if s["name"].lower() == name:
                print_student_details(s)
                found = True
    if not found:
        print("Student not found.\n")

def view_students():
    if len(students) == 0:
        print("No students yet.\n")
        return

    for i, s in enumerate(students, 1):
        present_days = s["attendance"].count("Present")
        total_days = len(s["attendance"])

        if total_days > 0:
            attendance_info = f"{present_days}/{total_days} present"
        else:
            attendance_info = "No attendance recorded"
            
        birth_parts = s["birth_date"].split("-")
        if len(birth_parts) >= 1:
            birth_year = int(birth_parts[0])
            age = 2025 - birth_year  
        else:
            age = "Unknown"

        avg = s["average"]
        avg = int(avg * 100) / 100.0

        print(f"{i}. {s['name']} (ID: {s['id']}), Grade: {s['grade']}, Avg: {avg}")
        if s["average"] >= 50:
            status = " Passed" 
        else:
            status = " Failed" 
        print(f"   Status: {status}")
        print(f"   Gender: {s['gender']}, Age: {age}")
        print(f"   Attendance: {attendance_info}")

    print()


def update_student():
    uid = input("Enter student ID to update: ").strip()
    for s in students:
        if s["id"] == uid:
            name = input(f"New name [{s['name']}]: ").strip()
            if name:
                s["name"] = name
            gender = input(f"New gender [{s['gender']}]: ").strip().upper()
            if gender:
                s["gender"] = gender
            bdate = input(f"New birth date [{s['birth_date']}]: ").strip()
            if bdate:
                s["birth_date"] = bdate
            grade = input(f"New grade [{s['grade']}]: ").strip()
            if grade and grade != s["grade"]:
                s["grade"] = grade
                s["grades"] = input_grades(grade)
                s["average"] = calculate_average(s["grades"])
            print("Student updated.\n")
            return
    print("Student not found.\n")

def delete_student():
    sid = input("Enter student ID to delete: ").strip()
    for i, s in enumerate(students):
        if s["id"] == sid:
            students.pop(i)
            print("Student deleted.\n")
            return
    print("Student not found.\n")

def top_students():
    if len(students) == 0:
        print("No students to rank.\n")
        return
    
    ranked_students = students[:]
    
    for i in range(len(ranked_students)):
        max_index = i
        for j in range(i + 1, len(ranked_students)):
            if ranked_students[j]["average"] > ranked_students[max_index]["average"]:
                max_index = j
        ranked_students[i], ranked_students[max_index] = ranked_students[max_index], ranked_students[i]
        
    print("Top 10 Students:")
    limit = 10
    if len(ranked_students) < 10:
        limit = len(ranked_students)

    for i in range(limit):
        s = ranked_students[i]
        print(f"{i+1}. {s['name']} - Avg: {s['average']}")
print()


def record_attendance():
    sid = input("Enter student ID for attendance: ").strip()
    for s in students:
        if s["id"] == sid:
            status = track_attendance()
            s["attendance"].append(status)
            print("Attendance recorded.\n")
            return
    print("Student not found.\n")

def menu():
    while True:
        print("Egypt School Student Management System".center(120, "="))
        print("1 - Add Student")
        print("2 - View Students")
        print("3 - Search Student")
        print("4 - Update Student")
        print("5 - Delete Student")
        print("6 - Top 10 Students")
        print("7 - Record Attendance")
        print("8 - Exit")
        ch = input("Enter your choice: ").strip()
        if ch == "1":
            add_student()
        elif ch == "2":
            view_students()
        elif ch == "3":
            search_student()
        elif ch == "4":
            update_student()
        elif ch == "5":
            delete_student()
        elif ch == "6":
            top_students()
        elif ch == "7":
            record_attendance()
        elif ch == "8":
            break
        else:
            print("Invalid input.\n")

menu()
