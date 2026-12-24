# default arguments = A default value for certain parameters
#                     default is used when that argument is omitted(ignored)
#                     make your functions more flexible,reduces # of arguments
#                     1. positional, 2. DEFAULT, 3. keyword, 4. arbitrary

#exp1
#set "default" directly inside function
def net_price(list_price,discount=0.0,tax=0.05):
    return list_price *(1-discount)*(1+tax)
print(net_price(500))

#但是也可以设置，就算有default 因为是flexible的
print(net_price(500,0.1))
print(net_price(500,0.1,0))

#count up timer
import time

def count(end,start=0): # default can set only after positional (arguments)
    for x in range(start,end+1):
        print(x)
        time.sleep(1)
    print("DONE!")

count(10)

#也可以start在不同时间
count(30,15)
