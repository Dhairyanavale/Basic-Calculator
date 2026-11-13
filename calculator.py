CONVERSIONS = {
    "km_to_miles": 0.621371,
    "temp_mult": 9 / 5,
    "temp_offset": 32
}

def read_number(prompt):
    """Safely reads a number using a while loop and try/except."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def add():
    """Performs addition."""
    print("\n--- Addition ---")
    num1 = read_number("Enter first number: ")
    num2 = read_number("Enter second number: ")
    print(f"Result: {num1} + {num2} = {num1 + num2}")

def subtract():
    """Performs subtraction."""
    print("\n--- Subtraction ---")
    num1 = read_number("Enter first number: ")
    num2 = read_number("Enter second number: ")
    print(f"Result: {num1} - {num2} = {num1 - num2}")

def multiply():
    """Performs multiplication."""
    print("\n--- Multiplication ---")
    num1 = read_number("Enter first number: ")
    num2 = read_number("Enter second number: ")
    print(f"Result: {num1} * {num2} = {num1 * num2}")

def divide():
    """Performs division with zero check."""
    print("\n--- Division ---")
    num1 = read_number("Enter first number: ")
    num2 = read_number("Enter second number: ")
    
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
        return
        
    print(f"Result: {num1} / {num2} = {num1 / num2}")

def convert_units():
    """Handles km to miles and Celsius to Fahrenheit conversions."""
    print("\n--- Unit Conversion ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    
    choice = input("Choose conversion (1-2): ").strip()
    
    if choice == '1':
        km = read_number("Enter distance in kilometers: ")
        miles = km * CONVERSIONS["km_to_miles"]
        print(f"{km} km = {miles:.4f} miles")
    elif choice == '2':
        celsius = read_number("Enter temperature in Celsius: ")
        fahrenheit = (celsius * CONVERSIONS["temp_mult"]) + CONVERSIONS["temp_offset"]
        print(f"{celsius}°C = {fahrenheit:.2f}°F")
    else:
        print("Invalid conversion choice.")

def show_menu():
    """Displays the main menu."""
    print("\n" + "=" * 35)
    print("      CALCULATOR & CONVERTER")
    print("=" * 35)
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Convert units")
    print("6. Quit")
    print("=" * 35)

def main():
    """Main program loop."""
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        
        if choice == '1':
            add()
        elif choice == '2':
            subtract()
        elif choice == '3':
            multiply()
        elif choice == '4':
            divide()
        elif choice == '5':
            convert_units()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == '__main__':
    main()