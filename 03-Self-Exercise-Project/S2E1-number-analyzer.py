#number analyzer
starting_num=int(input("Enter starting number: "))
ending_num=int(input("Enter ending number: "))


print("==== NUMBER ANALYZER ====")

for i in range(starting_num,ending_num+1):
    if i==7:
        print("Number 7 detected!")
        print("Analysis stopped")
        break
    if i%2==0:
        continue
    print(f"{i} is ODD")
print("=========================")
