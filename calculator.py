def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

while True:
    print("1.Add 2.Subtract 3.Multiply 4.Divide 5.Exit")
    choice = input("Enter choice: ")

    if choice == "5":
        break
    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue

    a = float(input("First number: "))
    b = float(input("Second number: "))

    if choice == "1":
        print(add(a, b))
    elif choice == "2":
        print(subtract(a, b))
    elif choice == "3":
        print(multiply(a, b))
    else:
        print(divide(a, b))