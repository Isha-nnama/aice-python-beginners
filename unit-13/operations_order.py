without_parens = 10 + 5 * 2      # 10 + 10 = 20

with_parens = (10 + 5) * 2       # 15 * 2 = 30

print("=" * 35)
print("OPERATOR PRECEDENCE")
print("=" * 35)
print(f"10 + 5 * 2   = {without_parens}")
print(f"(10 + 5) * 2 = {with_parens}")
print("=" * 35)

score = 100
print(f"\nStarting Score: {score}")

# 1. Add points for completing a quest (+=)
score += 50
print(f"Completed quest (+50):   {score}")

# 2. Subtract points for taking damage (-=)
score -= 30
print(f"Took damage (-30):       {score}")

# 3. Multiply score with a 2x bonus power-up (*=)
score *= 2
print(f"2x Bonus applied (*2):   {score}")

print("-" * 35)
print(f"Final Score: {score}")
