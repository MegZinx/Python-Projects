Student = {
    "Name": "",
    "Roll No": 0,
    "Marks": 0
}
studentList = []

def addStudent():
    studentNumber = int(input("Enter number of students(max-10): "))
    if studentNumber < 0 or studentNumber > 10:
        print("invalid Input")
        return
    print("------------------------")
    i = 1
    while i <= studentNumber:
        for key in Student:
            Student[key] = input(f"Enter {key} of Student {i}: ")
        if int(Student["Marks"]) < 0 or int(Student["Marks"]) > 100 or int(Student["Roll No"]) < 0:
            print("Please enter marks from 0-100 and roll no must be positive")
            continue
        studentList.append(Student.copy())
        i += 1
    print("Sucessfully added students")

def deleteStudent():
    rollNo = input("Enter the roll no of the student: ")
    found = False
    for student in studentList:
        if student["Roll No"] == rollNo:
            found = True
            print("------------------------")
            for key, value in student.items():
                print(f"{key}: {value}")
            print("------------------------")
            choice = int(input("Are you sure you want to delete student\n1.YES\n2.NO\n"))
            if choice == 1:
                studentList.remove(student)
            else:
                return
            print("Sucessfully removed Student")
    if not found:
        print("\nStudent not found")
    
def showStudents():
    print("------------------------")
    for student in studentList:
        for key, value in student.items():
            print(f"{key}: {value}")
    print("------------------------")
        
def showGrades():
    rollNo = input("Enter your roll no: ")
    found = False
    for student in studentList:
        if student["Roll No"] == rollNo:
            found = True
            print("------------------------")
            for key, value in student.items():
                print(f"{key}: {value}")
            if student["Marks"] >= '85':
                print("Grade: A+")
            elif student["Marks"] >= '80':
                print("Grade : A")
            elif student["Marks"] >= '75':
                print("Grade : B+")
            elif student["Marks"] >= '70':
                print("Grade : B")
            elif student["Marks"] >= '65':
                print("Grade : B-")
            elif student["Marks"] >= '60':
                print("Grade : C+")
            elif student["Marks"] >= '55':
                print("Grade : C")
            elif student["Marks"] >= '50':
                print("Grade : D")
            else:
                print("Grade : F")
            print("------------------------")
    if not found:
        print("\nStudent not found")

def showAverage():
    rollNo = input("Enter your roll no: ")
    found = False
    for student in studentList:
        if student["Roll No"] == rollNo:
            print("------------------------")
            for key, value in student.items():
                print(f"{key}: {value}")
            average = (float(student["Marks"])/100)*100
            print(average,"%")

print("_____Student Grade Manager_____")
while 1:
    choice = int(input("\nPlease pick from the menu\n\t1.Add Student\n\t2.Delete Student\n\t3.Show List of Students\n\t4.Show Grades\n\t5.Show Average\n\t6.Exit\n"))
    print("------------------------")
    match choice:
        case 1:
            addStudent()
        case 2:
            deleteStudent()
        case 3:
            showStudents()
        case 4:
            showGrades()
        case 5:
            showAverage()
        case 6:
            break