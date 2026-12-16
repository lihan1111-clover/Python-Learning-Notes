# dictionary = a collection of {key:value} pairs
#              ordered and changeable.No duplicates

capitals = {"USA":"Washington D.C.",
            "India":"New Delhi",
            "China":"Beijing",
            "Russia":"Moscow"}
#get the value of key
print(capitals.get("USA"))

#return "None" if not exist
print(capitals.get("Japan"))

#check whether 'get' or not
if capitals.get("Japan"):
    print("The capital exists")
else:
    print("The capital does not exist")

#update--->insert new {key:value} pair
capitals.update({"Germany":"Berlin"})
print(capitals)

#change the value
capitals.update({"USA":"Detroit"})
print(capitals)

#remove {key:value} pair
capitals.pop("China")
print(capitals)

#remove the latest insert {key:value} pair
capitals.popitem()
print(capitals)

#clear all
capitals.clear()
print(capitals)

#print key only
keys=capitals.keys()
print(keys)

#exp
for key in capitals.keys():
    print(key)

#print value only
values=capitals.values()
print(values)

#exp
for value in capitals.values():
    print(value)

#print in [(),(),()]
items=capitals.items()
print(items)

#print key:value
for key,value in capitals.items():
    print(f"{key}: {value}")
