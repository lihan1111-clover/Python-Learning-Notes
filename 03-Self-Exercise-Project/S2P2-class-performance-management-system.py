#class performance management system
classes = {
    "Class A": {
        "Alex": 85,
        "Ben": 42,
        "Cindy": 91
    },
    "Class B": {
        "David": 58,
        "Emma": 76,
        "Frank": 35
    },
    "Class C": {
        "Grace": 88,
        "Henry": 49,
        "Ivy": 95
    }
}

total_students = 0
total_passed = 0
total_failed = 0
overall_total_score = 0

overall_highest_score = 0
overall_lowest_score = 100

overall_highest_student = ""
overall_lowest_student = ""

for Class,student_list in classes.items():
    passed=0
    failed=0
    highest_score=0
    lowest_score=100
    highest_student=""
    lowest_student=""
    print(f"\n========== {Class} =========")
    for student,marks in student_list.items():
        print(f"{student}: {marks}",end=" ")
        if marks >=50:
            result="Pass"
            passed+=1
            total_passed+=1
        else:
            result="Fail"
            failed+=1
            total_failed+=1
        print(f"- {result}")
        total_students += 1
        overall_total_score+=marks

        if marks > highest_score:
            highest_score = marks
            highest_student = student
        if marks < lowest_score:
            lowest_score = marks
            lowest_student= student

        if marks > overall_highest_score:
            overall_highest_score = marks
            overall_highest_student = student
        if marks < overall_lowest_score:
            overall_lowest_score = marks
            overall_lowest_student = student

    average=sum(student_list.values())/len(student_list)



    print(f"========= {Class} STATISTICS =========")
    print(f"Total Students: {len(student_list)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Average Score: {average:.2f}")
    print(f"Highest Score: {highest_student} - {highest_score}")
    print(f"Lowest Score: {lowest_student} - {lowest_score}")

print("\n========= OVERALL STATISTICS =========")

print(f"Total Students: {total_students}")
print(f"Total Passed: {total_passed}")
print(f"Total Failed: {total_failed}")
print(f"Average Score: {overall_total_score/total_students:.2f}")
print(f"Highest Score: {overall_highest_student} - {overall_highest_score}")
print(f"Lowest Score: {overall_lowest_student} - {overall_lowest_score}")
