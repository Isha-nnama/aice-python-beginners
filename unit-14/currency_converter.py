# Amount in Naira
amount = float(input("Enter an Amount in Naira: "))

# conversion of Naira to Dollars
one_dollar = 1391.94
naira_dollars = amount * one_dollar
print(f"Naira to Dollars: {naira_dollars:,.2f}")

# conversion of Naira to Euros
one_euro = 1489.30
naira_euros = amount * one_euro
print(f"Naira to Euros: {naira_euros:,.2f}")

#Conversion of dollar - euros
dollar_to_euro = 1.06
dollar_euros = naira_dollars * dollar_to_euro
print(f"Dollars to Euros: {dollar_euros:,.2f}")

