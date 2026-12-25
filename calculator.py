# Interactive Calculator and Unit Converter
# InternCircle - Project 01
# A beginner Python project

# Conversion values are kept here so they can be changed easily.
CONVERSION = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# This function keeps asking until the user enters a valid number.
def read_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Please enter a valid number.")


# Basic calculator functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSION["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSION["kg_to_pounds"]


# Currency conversion using a rate entered by the user.
def currency_converter():
    amount = read_number("Enter the amount: ")
    rate = read_number("Enter the exchange rate (target currency per 1 source currency): ")

    if rate < 0:
        print("Exchange rate cannot be negative.")
    else:
        print("Converted amount:", round(amount * rate, 2))


# Shows the unit conversion menu.
def unit_menu():
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Currency Converter")
        print("5. Back to Main Menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            value = read_number("Enter distance in kilometres: ")
            print(round(km_to_miles(value), 3), "miles")

        elif choice == "2":
            value = read_number("Enter temperature in Celsius: ")
            print(round(celsius_to_fahrenheit(value), 2), "Fahrenheit")

        elif choice == "3":
            value = read_number("Enter weight in kilograms: ")
            print(round(kg_to_pounds(value), 3), "pounds")

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            break

        else:
            print("Please choose an option from 1 to 5.")


# Main function of the program.
def main():
    while True:
        print("\n==============================")
        print("     MY PYTHON CALCULATOR")
        print("==============================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit and Currency Converter")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "6":
            print("Thank you for using my calculator. Goodbye!")
            break

        elif choice in ("1", "2", "3", "4"):
            first = read_number("Enter the first number: ")
            second = read_number("Enter the second number: ")

            if choice == "1":
                result = add(first, second)
            elif choice == "2":
                result = subtract(first, second)
            elif choice == "3":
                result = multiply(first, second)
            else:
                result = divide(first, second)

            print("Result:", result)

        elif choice == "5":
            unit_menu()

        else:
            print("Invalid choice. Please select a number from 1 to 6.")


# Program starts here.
if __name__ == "__main__":
    main()
