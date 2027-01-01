# Python solutions for all exercises
# Choose a question from the menu and enter the required values.

def rectangle():
    length = float(input("Enter the length: "))
    width = float(input("Enter the width: "))
    area = length * width
    perimeter = 2 * (length + width)
    print("Area =", area)
    print("Perimeter =", perimeter)


def age_in_days():
    age = int(input("Enter your age in years: "))
    months = age * 12
    days = age * 365
    print("Age in months =", months)
    print("Age in days =", days)


def currency():
    usd = float(input("Enter the amount in USD: "))
    rate = float(input("Enter today's exchange rate (IQD for 1 USD): "))
    iqd = usd * rate
    print("Amount in IQD = {:,.2f}".format(iqd))


def last_digit():
    number = int(input("Enter an integer: "))
    last = abs(number) % 10
    without_last = number // 10
    print("Last digit =", last)
    print("Number without the last digit =", without_last)


def exam_time():
    minutes = int(input("Enter the time in minutes: "))
    hours = minutes // 60
    remaining_minutes = minutes % 60
    print("{} minutes = {} h {} min".format(minutes, hours, remaining_minutes))


def temperature():
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (9 / 5) * celsius + 32
    print("Temperature in Fahrenheit =", fahrenheit)


def pass_or_fail():
    mark = float(input("Enter the student's mark: "))
    if mark >= 50:
        print("Pass")
    else:
        print("Fail")


def largest_of_three():
    first = float(input("Enter the first number: "))
    second = float(input("Enter the second number: "))
    third = float(input("Enter the third number: "))
    largest = max(first, second, third)
    print("The largest number is", largest)


def main():
    while True:
        print("\n===== Python Practice Exercises =====")
        print("1. Rectangle (Practice P1)")
        print("2. Age in days (Practice P2)")
        print("3. Currency: USD to IQD (Practice P3)")
        print("4. Last digit (Practice P4)")
        print("5. Exam time (Practice P5)")
        print("6. Temperature: Celsius to Fahrenheit (Exercise 1)")
        print("7. Rectangle (Exercise 1)")
        print("8. Pass or fail (Exercise 1)")
        print("9. Largest of three (Exercise 1)")
        print("0. Exit")

        choice = input("Choose a question (0-9): ")

        if choice == "1":
            rectangle()
        elif choice == "2":
            age_in_days()
        elif choice == "3":
            currency()
        elif choice == "4":
            last_digit()
        elif choice == "5":
            exam_time()
        elif choice == "6":
            temperature()
        elif choice == "7":
            rectangle()
        elif choice == "8":
            pass_or_fail()
        elif choice == "9":
            largest_of_three()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a number from 0 to 9.")


if __name__ == "__main__":
    main()
