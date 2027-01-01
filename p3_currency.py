"""
P3 - Currency
Read an amount in USD and today's rate. Print the amount in IQD with commas.
"""

usd = float(input("Enter amount in USD: "))
rate = float(input("Enter today's exchange rate (IQD per USD): "))

iqd = usd * rate

print(f"{iqd:,.0f} IQD")
