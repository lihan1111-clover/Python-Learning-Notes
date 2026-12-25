# list comprehension = A concise way to create lists in Python
#                      Compact and easier to read than traditional loops
#                      [expression for value in iterable if condition]

#exp(normal way)
doubles=[]
for x in range (1,11):
    doubles.append(x*2)
print(doubles)

#list comprehension way
doubles=[x*2 for x in range(1,11)]
print(doubles)   

#exp
doubles=[x*2 for x in range(1,11)]
triples=[y*3 for y in range(1,11)]
squares=[z**2 for z in range(1,11)]

print(doubles)
print(triples)
print(squares) 

#string
fruits = ["apple", "orange", "banana","coconut"]
fruits=[fruit.upper() for fruit in fruits]
print(fruits)


#exp
numbers=[1,-2,3,-4,5,-6,8]
positive_nums=[num for num in numbers if num>0]
negative_nums=[num for num in numbers if num<0]
even_num=[num for num in numbers if num%2==0]
odd_num=[num for num in numbers if num%2!=0]

print(positive_nums)
print(negative_nums)
print(even_num)
print(odd_num)

#exp
grades=[85,42,79,90,56,61,30]
passing_grades=[grade for grade in grades if grade>=60]

print(passing_grades)
