def make_students(name, score):
    avg = sum(score)/len(score)
    student_dictionary = {"Names":name, "Scores":score,"Avg":avg}
    return student_dictionary

def class_summary(students):
    high = 0
    highest_student = None

    #for loop to find the highest average
    for student in students:
        if student["Avg"]>high:
            high =student['Avg']

    #for loop to return the actual dictionary object
    for student_to in students:
        if student_to["Avg"] == high:
            highest_student = student_to

    return highest_student

student1 = make_students("Luois",[90,80,50,81,28])
student2 = make_students("Adlero", [18,24,91,34,29])
student3 = make_students("Ryan",[45,9,17,39,90,3,1000])
student_list = (student1,student2,student3)

print(class_summary(student_list))

