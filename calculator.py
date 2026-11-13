def get_num(prompt):
    while True:
        try:
            return float(input(prompt))
        except:
            print("Please enter a valid number.")

def calc():
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Convert\n6. Exit")
        choice = input("Choice: ").strip()
        
        if choice == '1':
            a = get_num("First: ")
            b = get_num("Second: ")
            print("Result:", a + b)
        elif choice == '2':
            a = get_num("First: ")
            b = get_num("Second: ")
            print("Result:", a - b)
        elif choice == '3':
            a = get_num("First: ")
            b = get_num("Second: ")
            print("Result:", a * b)
        elif choice == '4':
            a = get_num("First: ")
            b = get_num("Second: ")
            if b == 0:
                print("Can't divide by zero!")
            else:
                print("Result:", a / b)
        elif choice == '5':
            sub = input("1) KM to Miles\n2) C to F\nChoose: ")
            if sub == '1':
                km = get_num("KM: ")
                print(km * 0.621371, "miles")
            elif sub == '2':
                c = get_num("Celsius: ")
                print((c * 9/5) + 32, "F")
        elif choice == '6':
            break
        else:
            print("Wrong choice, try 1-6")

if __name__ == "__main__":
    calc()
