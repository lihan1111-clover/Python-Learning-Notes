students = {
    "Alex": 85,
    "Ben": 42,
    "Cindy": 91,
    "David": 58,
    "Emma": 76
}

def get_pass_count(student_data):
    pass_count = 0
    for student,mark in student_data.items():
        if mark>=50:
            pass_count += 1
    return pass_count

def get_average(student_data):
    average = sum(student_data.values()) / len(student_data)
    return average

def get_highest(student_data):
    highest_score=0
    highest_student=""
    for student,mark in student_data.items():
        if mark>highest_score:
            highest_score=mark
            highest_student=student
    return highest_student


print(f"Total students passed: {get_pass_count(students)}")
print(f"Class average: {get_average(students):.2f}")
print(f"Highest performing student: {get_highest(students)}")
