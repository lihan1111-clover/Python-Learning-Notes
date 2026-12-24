# *args    = allows you to pass multiple non-key arguments (tuple)
# **kwargs = allows you to pass multiple keyword-arguments (dictionary)
#            * unpacking operator
#            1. positional 2. default 3. keyword 4. ARBITRARY
#基本上等于可以无限insert value吧 应该是这样，就是没有限制

# *
def add(*nums):
    total = 0
    for num in nums:
        total += num
    return total

print(add(1, 2, 3, 4, 5))

def display_name(*args):
    for arg in args:
        print(arg,end=" ")

display_name("Dr.","Spongebob","Harold","Squarepants","III")



# **

#key in xxx.keys()
#value in xxx.values()
#key,value in xxx.items()
def print_address(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

print_address(street="123 Fake St.",
              apt="100",
              city="Detroit",
              state="MI",
              zip="54321")

#exp
def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg,end=" ")
    print()
    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')} {kwargs.get('zip')}, {kwargs.get('state')}")


shipping_label("Dr.","Spongebob","Squarepants","III",
               street="123 Fake St.",
               apt="#100",
               city="San Francisco",
               state="CA",
               zip="9410",)
