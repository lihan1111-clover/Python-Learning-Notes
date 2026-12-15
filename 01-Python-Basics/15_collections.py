# collection = single "variable" used to store multiple values
# List = [] ordered and changeable. Duplicates OK
# Set  = {} unordered and immutable (can't change value), but Add/Remove OK.NO duplicates
# Tuple= () ordered and unchangeable. Duplicates OK. FASTER

#method available to collection
print(dir(fruits))

#method available to collection with descriptions
print(help(fruits))

# 1.List
fruits=["apple","orange","banana","coconut"]

#print all
print(fruits)

#use [] inside with number from 0
#print 1st one
print(fruits[0])

#second
print(fruits[1])

#first 3
print(fruits[0:3])

#every second elements
print(fruits[::2])

#length
print(len(fruits))

#for loop
for fruit in fruits:
    print(fruit)

#Return Boolean
#in---> inside?
print("apple" in fruits)
print("pineapple" in fruits)

#can change
fruits[0]="pineapple"

for fruit in fruits:
    print(fruit)

#append---> add element to end of list
fruits.append("pineapple")
print(fruits)

#remove-->remove element
fruits.remove("apple")
print(fruits)

#insert---> put value within it.0, ( with the beginning)
fruits.insert(0,"pineapple")
print(fruits)

#sort 排列/分类 ，这个是跟着abc
fruits.sort()
print(fruits)

#倒反
fruits.reverse()
print(fruits)

#跟着alphabat 倒反
fruits.sort()
fruits.reverse()
print(fruits)

#清除
fruits.clear()
print(fruits)

#.index--->print在第几个
print(fruits.index("banana"))

#count--->数一数
print(fruits.count("banana"))




#2. Sets

#unordered (different order with each run)
fruits={"apple","orange","banana","coconut"}
print(fruits)
print(len(fruits))
print("pineapple" in fruits)

#print(fruits[]）
#not available,because unordered

#add within
fruits.add("pineapple")
print(fruits)

#remove
fruits.remove("apple")
print(fruits)

#remove whatever 1st elements randomly
fruits.pop()
print(fruits)

#clear
fruits.clear()
print(fruits)




# 3.Tuple

#ordered and unchangeable
fruits=("apple","orange","banana","coconut")

#index
print(fruits.index("apple"))

#count
print(fruits.count("apple"))

#for loop available









