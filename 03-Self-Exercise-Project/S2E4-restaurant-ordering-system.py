#restaurant ordering system
menu={1:{"name":"Burger","price":12},
      2:{"name":"Pizza","price":20},
      3:{"name":"Fried Rice","price":8},
      4:{"name":"Chicken Chop","price":18},
      5:{"name":"Spaghetti","price":15},}

order=[]
total_items_ordered=0
total_quantity=0
total_bill=0

print("==== MENU =====")

for number,item in menu.items():
    print(f"{number}. {item['name']:14} RM{item['price']:.2f}")
print("0. Finish Order")
print("===============")

while True:
    choice=int(input("Enter your choice: "))
    while choice not in [0,1,2,3,4,5]:
        print("Invalid choice. Please try again.")
        choice=int(input("Enter your choice: "))
    if choice == 0:
        break
    else:
        selected_item=menu[choice]
    quantity = int(input("Enter quantity: "))
    while quantity <= 0:
        print("Invalid quantity. Please try again.")
        quantity = int(input("Enter quantity: "))

    if quantity ==1:
        print(f"Added {quantity} {selected_item['name']}")
    else:
        print(f"Added {quantity} {selected_item['name']}(s)")

    subtotal=selected_item["price"]*quantity

    order.append({"name": selected_item["name"],
                  "price": selected_item["price"],
                  "quantity": quantity,
                  "subtotal": subtotal
                  })

for item in order:
    total_items_ordered+=1
    total_quantity+=item["quantity"]
    total_bill+=item["subtotal"]


print("=========== RECEIPT ==========")
print(f"{'Food':10} {'Qty':>3} {'Subtotal':>10}")
for info in order:
    print(f"{info['name']:10} {info["quantity"]:>3} RM{info["subtotal"]:>8,.2f} ")

print("------------------------------")
print(f"Total Items Ordered: {total_items_ordered}")
print(f"Total Quantity: {total_quantity}")
print(f"Total Bill: RM{total_bill:.2f}")
print("==============================")
