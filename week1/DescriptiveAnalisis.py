import pandas as pd

# 1. Data setup (已包含新增的 sold_product 列)
sales = pd.DataFrame({    
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],    
    "sales_k": [80, 85, 20, 95, 51, 30],
    "sold_product": [32, 66, 121, 600, 20, 999],
})

# 原有功能：计算平均销售额与最高销售额月份
average = sales["sales_k"].mean()
highest_sales = sales["sales_k"].max()
highest_index = sales["sales_k"].idxmax()
highest_month = sales.loc[highest_index, "month"]

print("Average sales ($k):", average)
print("Highest sales ($k):", highest_sales)
print("Highest-sales month:", highest_month)
print("-" * 40)

# 2. Print the month with least sale (找出销售额最低的月份)
lowest_sales = sales["sales_k"].min()
lowest_index = sales["sales_k"].idxmin()
lowest_month = sales.loc[lowest_index, "month"]
print("Lowest sales ($k):", lowest_sales)
print("Lowest-sales month:", lowest_month)
print("-" * 40)

# 3. Print the sum of the sales for the whole 6 months (计算6个月总销售额)
total_sales = sales["sales_k"].sum()
print("Total sales for 6 months ($k):", total_sales)
print("-" * 40)

# 4. Print the average sale price of a product for each month (计算每月单个产品平均售价)
# 注意：sales_k 单位是 $k，所以要乘以 1000 换算成实际金额
sales["avg_product_price"] = (sales["sales_k"] * 1000) / sales["sold_product"]

print("Average sale price of a product for each month ($):")
for index, row in sales.iterrows():
    print(f"{row['month']}: ${row['avg_product_price']:.2f}")