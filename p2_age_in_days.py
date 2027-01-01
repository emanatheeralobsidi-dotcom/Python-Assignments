"""
P2 - Age in days
Read an age in years. Print it in months and in days (365 days a year).
"""

years = float(input("Enter age in years: "))

months = years * 12
days = years * 365

print(f"Age in months: {months}")
print(f"Age in days: {days}")
