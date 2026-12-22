#final

#Exercise 1 ---> Sales Performance Analyzer

sales = [120, 85, 200, 150, 90, 250, 175, 60]
qualified_sales=[]
num_of_qualified_days=0
total_qualified_sales=0

for sale in sales:
    if sale >=100:
        qualified_sales.append(sale)
        num_of_qualified_days+=1
        total_qualified_sales+=sale
average=total_qualified_sales/num_of_qualified_days


print("====== SALES REPORT ======")
print(f"\nQualified Sales: {qualified_sales}")
print(f"Number of Qualified Days: {num_of_qualified_days}")
print(f"Total Qualified Sales: RM{total_qualified_sales}")
print(f"Average Qualified Sales: RM{average:.2f}")
print(f"Highest Sales: {max(sales)}")
