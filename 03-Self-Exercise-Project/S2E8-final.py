#final

#Exercise 1 ---> Sales Performance Analyzer

sales = [120, 85, 200, 150, 90, 250, 175, 60]
qualified_sales=[]
num_of_qualified_days=0
total_qualified_sales=0

for sale in sales:
    if sale >=100:
        qualified_sales.append(sale)
        num_of_qualified_days+=1
        total_qualified_sales+=sale
average=total_qualified_sales/num_of_qualified_days


print("====== SALES REPORT ======")
print(f"\nQualified Sales: {qualified_sales}")
print(f"Number of Qualified Days: {num_of_qualified_days}")
print(f"Total Qualified Sales: RM{total_qualified_sales}")
print(f"Average Qualified Sales: RM{average:.2f}")
print(f"Highest Sales: {max(sales)}")



#Exercise 2 ---> Student Performance Analyzer


students = {
    "Alex": 85,
    "Ben": 42,
    "Cindy": 91,
    "David": 58,
    "Emma": 76,
    "Frank": 35,
    "Grace": 88
}
passed=0
failed=0
total_score=0
highest_score=0
lowest_score=100
highest_student=""
lowest_student=""

for student,marks in students.items():
    print(f"{student}: {marks}",end=" ")
    if marks >=50:
        result="Pass"
        passed+=1
    else:
        result="Fail"
        failed+=1
    print(f"- {result}")
    total_score+=marks
    if marks>highest_score:
        highest_score=marks
        highest_student=student
    elif marks<lowest_score:
        lowest_score=marks
        lowest_student=student


average_score=total_score/len(students)

print(f"\nTotal Students Passed: {passed}")
print(f"Total Students Failed: {failed}")
print(f"Average Score: {average_score:.2f}")
print(f"Highest:   {highest_student} {highest_score}")
print(f"Lowest:   {lowest_student} {lowest_score}")
