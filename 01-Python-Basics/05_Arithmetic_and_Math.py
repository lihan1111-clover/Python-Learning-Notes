friends=10
#friends=friends+1
#friends +=1

#friends=friends-2
#friends -=1

#friends=friends*2
#friends *=2

#friends=friends/2
#friends /=2

#friends= friends ** 2
#friends **=2

#remainder= friends %  2

#x=3.14
#y=-4
#z=5

#result=round(x)
#result=abs(y)
#result=pow(2,3)
#result=max(x,y,z)
#result=min(x,y,z)
#print(result)

import math
x=9.1

print(math.pi)
print(math.e)
result=math.sqrt(x)
result=math.ceil(x)
result=math.floor(x)

print(result)

#Calcuate Circumference of Circle
import math
radius=float(input("Enter the radius of a circle:"))

circumference=2*math.pi*radius
print(f"The circumference of the circle is {round(circumference,2)}cm")

#Calculate Area of Circle
import math
radius=float(input("Enter the radius of the circle: "))

area = math.pi * radius ** 2

print(f"Area of the circle is {round(area,2)}cm^2")

#Calculate Sides of Right-angled triangle
import math

a=float(input("Enter side a: "))
b=float(input("Enter side b: "))

c=math.sqrt((pow(a,2)+pow(b,2)))

print(f"SIde C={c}")

