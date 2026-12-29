import math

# Quarterly revenue figures in Naira (₦)
quarterly_sales = [1450000.50, 2180500.75, 1890250.00, 2740800.25]

# 1. Built-in functions: sum(), len(), max(), and min()
total_revenue = sum(quarterly_sales)
num_quarters = len(quarterly_sales)
average_revenue = total_revenue / num_quarters
highest_quarter = max(quarterly_sales)
lowest_quarter = min(quarterly_sales)

# 2. Math module function: math.sqrt() to calculate standard deviation
variance = sum((x - average_revenue) ** 2 for x in quarterly_sales) / num_quarters
std_deviation = math.sqrt(variance)

# 3. Print formatted financial report (thousands separator + 2 decimal places)
print("=" * 42)
print("ANNUAL FINANCIAL SUMMARY REPORT")
print("=" * 42)
print(f"Total Revenue:      ₦{total_revenue:,.2f}")
print(f"Quarterly Average:  ₦{average_revenue:,.2f}")
print(f"Highest Quarter:    ₦{highest_quarter:,.2f}")
print(f"Lowest Quarter:     ₦{lowest_quarter:,.2f}")
print(f"Standard Deviation: ₦{std_deviation:,.2f}")
print("=" * 42)

