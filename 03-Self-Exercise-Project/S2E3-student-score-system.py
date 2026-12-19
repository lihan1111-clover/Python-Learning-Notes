#student score system

num_of_students=int(input("Enter number of students: "))
total_marks=[]
student_passed=0
student_failed=0

while num_of_students <=0:
    print("Invalid number of students!")
    num_of_students = int(input("Enter number of students: "))

for student in range(1,num_of_students+1):
    score=float(input(f"Enter student {student} score: "))
    while score >100 or score<0:
        print("Invalid score!Enter again.")
        score=float(input(f"Enter student {student} score: "))

    total_marks.append(score)
    if score>=50:
        student_passed+=1
    else:
        student_failed+=1



print("==== STUDENT SCORE ANALYZER ====")
print(f"Total marks: {sum(total_marks)}")
print(f"Average marks: {sum(total_marks)/num_of_students:.2f}")
print(f"Highest marks: {max(total_marks)}")
print(f"Lowest marks: {min(total_marks)}")
print(f"Student Passed: {student_passed}")
print(f"Student Failed: {student_failed}")
