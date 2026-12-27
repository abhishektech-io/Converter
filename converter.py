
def convert_length():
    print("\n--- Length Converter ---")
    print("1. Kilometers to Meters")
    print("2. Meters to Kilometers")
    print("3. Centimeters to Meters")
    
    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3"]:
        print("Invalid choice!")
        return

    try:
        value = float(input("Enter value: "))

        if value < 0:
            print("Value cannot be negative.")
        elif choice == "1":
            print("Result:", value * 1000, "meters")
        elif choice == "2":
            print("Result:", value / 1000, "kilometers")
        elif choice == "3":
            print("Result:", value / 100, "meters")

    except ValueError:
        print("Please enter a valid number!")


def convert_weight():
    print("\n--- Weight Converter ---")
    print("1. Kilograms to Grams")
    print("2. Grams to Kilograms")
    print("3. Kilograms to Pounds")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3"]:
        print("Invalid choice!")
        return

    try:
        value = float(input("Enter value: "))

        if value < 0:
            print("Value cannot be negative.")
        elif choice == "1":
            print("Result:", value * 1000, "grams")
        elif choice == "2":
            print("Result:", value / 1000, "kilograms")
        elif choice == "3":
            print("Result:", value * 2.20462, "pounds")

    except ValueError:
        print("Please enter a valid number!")


def convert_temperature():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2"]:
        print("Invalid choice!")
        return

    try:
        value = float(input("Enter temperature: "))

        if choice == "1":
            print("Result:", (value * 9/5) + 32, "Fahrenheit")
        elif choice == "2":
            print("Result:", (value - 32) * 5/9, "Celsius")

    except ValueError:
        print("Please enter a valid number!")


# Main Program
while True:
    print("\n========== UNIT CONVERTER ==========")
    print("1. Length Conversion")
    print("2. Weight Conversion")
    print("3. Temperature Conversion")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        convert_length()

    elif choice == "2":
        convert_weight()

    elif choice == "3":
        convert_temperature()

    elif choice == "4":
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid choice! Please select 1 to 4.")
