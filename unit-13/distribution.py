# 1. Set up total items and number of groups
total_items = 53
num_groups = 5

# 2. Calculate complete shares and leftovers
items_per_group = total_items // num_groups
leftover_items = total_items % num_groups

# 3. Determine whether total_items is even or odd
is_even = (total_items % 2 == 0)
parity = "Even" if is_even else "Odd"

# 4. Print the results
print("=" * 35)
print("ITEM DISTRIBUTION SUMMARY")
print("=" * 35)
print(f"Total Items:      {total_items} ({parity})")
print(f"Number of Groups: {num_groups}")
print(f"Complete Shares:  {items_per_group} per group")
print(f"Leftover Items:   {leftover_items}")
print("=" * 35)

