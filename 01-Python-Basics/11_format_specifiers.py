#format specifiers = {:flags} format a value based on what
#                    flags are inserted

# .(number)f=round to that many decimal places(fixed point)
# :(number)=allocate that many spaces
# :03=allocate and zero pad that many spaces
# :< = left justify
# :> = right justify
# :^ =center align
# :+ =use a plus sign to indicate positive value
# := =place sign to leftmost position
# :  =insert a space before positive numbers
# :, =comma separator

#when using f string
#need to add : first then followed by format specifiers

price1 =3000000.14159
price2 =-9870.65
price3 =1200.34

#.number--->decimal places
print(f"Price 1 is ${price1:.1f}")
print(f"Price 2 is ${price2:.1f}")
print(f"Price 3 is ${price3:.1f}")

#number---->allocate spaces
print(f"Price 1 is ${price1:10}")
print(f"Price 2 is ${price2:10}")
print(f"Price 3 is ${price3:10}")

#zero padded
print(f"Price 1 is ${price1:010}")
print(f"Price 2 is ${price2:010}")
print(f"Price 3 is ${price3:010}")

# < left justifiers
print(f"Price 1 is ${price1:<10}")
print(f"Price 2 is ${price2:<10}")
print(f"Price 3 is ${price3:<10}")

# > right justifiers
print(f"Price 1 is ${price1:>10}")
print(f"Price 2 is ${price2:>10}")
print(f"Price 3 is ${price3:>10}")

# center align
print(f"Price 1 is ${price1:^10}")
print(f"Price 2 is ${price2:^10}")
print(f"Price 3 is ${price3:^10}")

# + display plus sign
print(f"Price 1 is ${price1:+}")
print(f"Price 2 is ${price2:+}")
print(f"Price 3 is ${price3:+}")

# spaces
print(f"Price 1 is ${price1: }")
print(f"Price 2 is ${price2: }")
print(f"Price 3 is ${price3: }")

#comma separators
print(f"Price 1 is ${price1:,}")
print(f"Price 2 is ${price2:,}")
print(f"Price 3 is ${price3:,}")

#combination
print(f"Price 1 is ${price1:+,.2f}")
print(f"Price 2 is ${price2:+,.2f}")
print(f"Price 3 is ${price3:+,.2f}")
