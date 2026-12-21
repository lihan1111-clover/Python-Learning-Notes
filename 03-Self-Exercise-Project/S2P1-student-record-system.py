#student record system
students = {
    "Alex": 85,
    "Ben": 72,
    "Cindy": 93,
    "David": 48,
    "Emily": 67
}


for key,value in students.items():
    print(f"{key:10}: {value}",end=" ")
    if value >=50:
        print("| Pass")
    else:
        print("| Fail")

total_marks=sum(students.values())
num_of_students=len(students)
average_marks=total_marks/num_of_students


print("\n====== STATISTICS ======")
print(f"Total Students: {num_of_students}")
print(f"Average Marks: {average_marks:.2f}")
print(f"Highest Marks: {max(students.values())}")
print(f"Lowest Marks: {min(students.values())}")
