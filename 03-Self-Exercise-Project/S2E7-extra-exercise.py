#Exercise 1 - Find the Top Student
students = {
    "Alex": 85,
    "Ben": 72,
    "Cindy": 93,
    "David": 48,
    "Emily": 67
}
highest_marks=max(students.values())
for student in students:
    if students[student] == highest_marks:
        print(f"Top Student: {student}")
        print(f"Highest Marks: {highest_marks}")

#Exercise 2 - Count Student Results
pass_student=0
fail_student=0
for key, value in students.items():
    if value >=50:
        result="Pass"
        pass_student+=1
    else:
        result="Fail"
        fail_student+=1
total_student=pass_student + fail_student
pass_rate=pass_student/total_student *100
print(f"\nTotal Pass: {pass_student}")
print(f"Total Fail: {fail_student}")
print(f"Pass Rate: {pass_rate}%")

#Exercise 3 - Nested Loop Introduction
groups = {
    "Group A": ["Alex", "Ben", "Cindy"],
    "Group B": ["David", "Emily"],
    "Group C": ["John", "Mike", "Sarah"]
}
for group, students_list in groups.items():
    print(f"\n{group}")
    for student in students_list:
        print(f"- {student}")


#Exercise 4 - Nested Loop Challenge
groups = {
    "Group A": [85, 72, 93],
    "Group B": [48, 67],
    "Group C": [90, 55, 78]
}

for group,marks_list in groups.items():
    total_marks = 0
    count = 0

    print(f"\n{group}:")

    for marks in marks_list:
        print(f"{marks}")
        total_marks += marks
        count += 1

    average_marks = total_marks / count
    print(f"Average Marks: {average_marks:.2f}")
