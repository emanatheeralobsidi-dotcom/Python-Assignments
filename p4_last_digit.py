"""
P4 - Last digit
Read an integer. Print its last digit and the number without it. Hint: % and //
"""

num = int(input("Enter an integer: "))

last_digit = abs(num) % 10
without_last = int(num / 10) if num < 0 else num // 10

print(f"Last digit: {last_digit}")
print(f"Number without last digit: {without_last}")
