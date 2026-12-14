CONVERSIONS = {
    "km_to_miles": 0.621371,
    "temp_mult": 9 / 5,
    "temp_offset": 32
}

#Core Logic (Shared with Flask)

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b

def km_to_miles(km: float) -> float:
    return round(km * CONVERSIONS["km_to_miles"], 4)

def miles_to_km(miles: float) -> float:
    return round(miles / CONVERSIONS["km_to_miles"], 4)

def celsius_to_fahrenheit(celsius: float) -> float:
    return round((celsius * CONVERSIONS["temp_mult"]) + CONVERSIONS["temp_offset"], 2)

def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return round((fahrenheit - CONVERSIONS["temp_offset"]) / CONVERSIONS["temp_mult"], 2)

#CLI Interface

def read_number(prompt):
    """Safely reads a number using a while loop and try/except."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def cli_convert_units():
    """Handles CLI unit conversions."""
    print("\n--- Unit Conversion ---")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    
    choice = input("Choose conversion (1-4): ").strip()
    
    if choice == '1':
        km = read_number("Enter distance in kilometers: ")
        print(f"{km} km = {km_to_miles(km)} miles")
    elif choice == '2':
        miles = read_number("Enter distance in miles: ")
        print(f"{miles} miles = {miles_to_km(miles)} km")
    elif choice == '3':
        c = read_number("Enter temperature in Celsius: ")
        print(f"{c}°C = {celsius_to_fahrenheit(c)}°F")
    elif choice == '4':
        f = read_number("Enter temperature in Fahrenheit: ")
        print(f"{f}°F = {fahrenheit_to_celsius(f)}°C")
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
        
        if choice in ('1', '2', '3', '4'):
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")
            try:
                if choice == '1':
                    print(f"Result: {num1} + {num2} = {add(num1, num2)}")
                elif choice == '2':
                    print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
                elif choice == '3':
                    print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
                elif choice == '4':
                    print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
            except ZeroDivisionError as e:
                print(f"Error: {e}")
        elif choice == '5':
            cli_convert_units()
        elif choice == '6':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == '__main__':
    main()