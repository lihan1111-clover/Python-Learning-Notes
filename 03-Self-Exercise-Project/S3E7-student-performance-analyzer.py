#Student Performance Management System

student_data = {
    "Class A": {
        "Alex": 85,
        "Ben": 42,
        "Cindy": 91,
        "David": 58
    },
    "Class B": {
        "Emma": 76,
        "Frank": 35,
        "Grace": 88,
        "Henry": 49
    },
    "Class C": {
        "Ivy": 95,
        "Jack": 67,
        "Kevin": 55,
        "Lily": 30
    }
}

def get_total_students(data):
    total = 0
    for student in data:
        total += len(data[student])
    return total

def get_pass_count(data):
    passed_mark=50
    pass_count = 0

    for classes, students in data.items():
        for marks in students.values():
            if marks>=passed_mark:
                pass_count += 1
    return pass_count

def get_average_score(data):
    total_marks=0
    for classes, students in data.items():
        for marks in students.values():
            total_marks += marks
    return total_marks/get_total_students(data)

def get_highest_student(data):
    highest_score=0
    highest_score_students=""
    for classes, students in data.items():
        for student,marks in students.items():
            if marks>highest_score:
                highest_score=marks
                highest_score_students=student
    return highest_score_students,highest_score

def get_failed_students(data):
    failed_marks=50
    failed_students_list=[]
    for classes, students in data.items():
        for student,marks in students.items():
            if marks<failed_marks:
                failed_students_list.append((student,marks))
    return failed_students_list

print(f"Total students: {get_total_students(student_data)}")
print(f"Passed count: {get_pass_count(student_data)}")
print(f"Average score: {get_average_score(student_data)}")
student,score=get_highest_student(student_data)
print(f"\nHighest score: {student} - {score}")
print("\nFailed students:")
for failed_student, their_marks in get_failed_students(student_data):
    print(f"{failed_student} - {their_marks}")

def get_class_summary(data):
    summary={}
    for classes,students in data.items():
        total_students=0
        pass_count=0
        fail_count=0
        total_marks=0
        for student,marks in students.items():
            total_students +=1
            total_marks +=marks
            if marks>=50:
                pass_count+=1
            else:
                fail_count+=1

        average_mark=total_marks/total_students
        summary[classes]={
            "total":total_students,
            "passed":pass_count,
            "failed":fail_count,
            "average":average_mark
        }
    return summary

print("\nClass Summary:")
class_summary=get_class_summary(student_data)

for classes,stats in class_summary.items():
    print(
        f"{classes}: "
        f"Total={stats['total']}, "
        f"Pass={stats['passed']}, "
        f"Fail={stats['failed']}, "
        f"Average={stats['average']:.2f}"
    )
