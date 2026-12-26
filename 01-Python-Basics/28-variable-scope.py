# variable scope = where a variable is visible and accessible
# scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in
#                    优先级---------------------------------------->
  
#Local
#if in func1,print b ---> cannot because cannot find the value
def func1():
    a=1
    print(a)
def func2():
    b=2
    print(b)

func1()
func2()

#Enclosed
def func1():
    x=1
    print(x)
    def func2():
        print(x)
    func2()

func1()

#Global

def func1():
    print(x)
def func2():
    print(x)

x=3

func1()
func2()

#Built-in

from math import e

def func1():
    print(e)

func1()
