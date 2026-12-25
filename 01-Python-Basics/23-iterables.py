# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterated(repeat) over in a loop

#list[] tuples()
numbers=[1,2,3,4,5]   #--->can change with ()

for number in reversed(numbers):
    print(number,end=" ")

#set
fruits={"apple","orange","banana","coconut"}

for fruit in fruits: #--->cannot reversed
    print(fruit)

#string
name="Bro Code"

for character in name:
	print(character,end=" ")

#dictionary

my_dictionary={"A":1,"B":2,"C":3}

for key,value in my_dictionary.items():
    print(f"{key} = {value}")
