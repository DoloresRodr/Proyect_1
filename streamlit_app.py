
student = input("Input the name of your students, if there are no more students, type STOP: ")
students = []
while not student == "STOP":
    students.append(student)
    student = input("Input the name of your students, if there are no more students, type STOP: ")
num_students = len(students)
def attendance(i):
    num_alumno = 0
    num_pres = 0
    num_abs = 0
    absent = []
    present = []
    for x in students:
        print("Is this student absent or present?: ")
        abs_or_pres = input(students[ num_alumno ])
        if abs_or_pres == "absent":
            
            absent.append(x)
            num_abs = num_abs+1
            num_alumno = num_alumno+1
        elif abs_or_pres == "present":
            
            present.append(x)
            num_pres = num_pres+1
            num_alumno = num_alumno+1
        else:
            print("Unvalid answer please try again")
    print("Number of present students: ", num_pres)
    print("Number of absent students: ", num_abs)
    print("Students absent: ", absent)
    print("Students present: ", present)
    percentage = (num_pres/num_alumno)*100
    print("Percentage of present students:", percentage, "%")
attendance(students)
