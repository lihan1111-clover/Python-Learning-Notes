#1d
#align it to make table
fruits=    ["apple","orange","banana","coconut"]
vegetables=["celery","carrots","potatoes"]
meats=     ["chicken","fish","turkey"]

#2d
groceries=[fruits,vegetables,meats]

#1st[]--->row (start with 0 as 1st)
#2nd[}--->column (start with 0 as 1st)
print(groceries[0][2])

#exp 1
for collection in groceries:
    for food in collection:
        print(food,end=" ")
    print()

#exp2 ---> keypad in phone

num_pad=((1,2,3),
         (4,5,6),
         (7,8,9),
         ("*",0,"#"))

for row in num_pad:
    for num in row:
        print(num,end=" ")
    print()
