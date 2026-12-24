# keyword arguments = an argument preceded by an identifier
#                     helps with readability
#                     order of arguments doesn't matter
#                     1. positional 2. default 3. KEYWORD 4. arbitrary

def hello(greeting,title,first,last):
    print(f"{greeting} {title}{first} {last}")
#在里面打出来，这样就算位置乱也没有事
#but positional (greeting) must be always first
hello("Hello",title="Mr.",last="Squarepants",first="Spongebob")

#exp
def get_phone(country,area,first,last):
    return f"{country}-{area}-{first}-{last}"

phone_num=get_phone(country=1,area=123,first=456,last=7890)
print(phone_num)
