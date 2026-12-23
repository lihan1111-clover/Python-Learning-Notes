#daily sales performance tracker

sales_data = {
    "Food":     [120, 85, 200, 150, 90],
    "Drinks":   [60, 75, 110, 95, 130],
    "Desserts": [45, 80, 95, 140, 70]
}

total_sales = 0
total_sales_record=0
overall_sales_hundred=[]
overall_highest_sale=0
overall_lowest_sale=200
overall_highest_sale_day=""
overall_lowest_sale_day=""
highest_overall_food_type=""
lowest_overall_food_type=""

for food_type,sales in sales_data.items():
    sale_hundred=[]
    highest_sale=0
    lowest_sale=200
    highest_sale_day=""
    lowest_sale_day=""
    day=0


    food_type=food_type.upper()
    print(f"\n========= {food_type} SALES REPORT =========")
    print(f"Total Sales: RM{sum(sales)}")
    print(f"Average Daily Sales: RM{sum(sales) / len(sales):.2f}")

    for sale in sales:
        day+=1

        if sale >= 100:
            sale_hundred.append(sale)
            overall_sales_hundred.append(sale)
        if sale > highest_sale:
            highest_sale=sale
            highest_sale_day=day
        if sale < lowest_sale:
            lowest_sale=sale
            lowest_sale_day=day
        total_sales+=sale
        total_sales_record+=1

        if sale > overall_highest_sale:
            overall_highest_sale=sale
            overall_highest_sale_day=day
            highest_overall_food_type=food_type
        if sale < overall_lowest_sale:
            overall_lowest_sale=sale
            overall_lowest_sale_day=day
            lowest_overall_food_type = food_type
    print(f"Day with sales >= RM100: {len(sale_hundred)}")
    print(f"Highest sale : Day {highest_sale_day} RM{highest_sale}")
    print(f"Lowest sale : Day {lowest_sale_day} RM{lowest_sale}")

print(f"\n========= OVERALL SALES REPORT =========")
print(f"Total Sales: RM{total_sales}")
print(f"Total Sales Record: {total_sales_record}")
print(f"Overall Average: {total_sales / total_sales_record:.2f}")
print(f"Day with Sales >= RM100: {len(overall_sales_hundred)}")

print(f"\nHighest Sales:")
print(f"{highest_overall_food_type} Day{overall_highest_sale_day} RM{overall_highest_sale}")

print(f"\nLowest Sales:")
print(f"{lowest_overall_food_type} Day{overall_lowest_sale_day} RM{overall_lowest_sale}")
