def add(a,b):
    ans = a + b
    print(ans)
def sub(a,b):
    ans = a - b
    print(ans)
def mul(a,b):
    ans = a * b
    print(ans)
def div(a,b):
    if b == 0:
        print("Error: Cannot divide by zero.")
    else:
        ans = a/b
        print(ans)
repeat = True
while repeat == True:
    while True:
        try:
            a = float(input("Enter your first number "))
            break
        except ValueError:
            print("Must enter a number ")
    while True:
        try:
            b = float(input("Enter your second number "))
            break
        except ValueError:
            print("Must enter a number ")
    while True:
        try:
            operation = int(input("What would you like to do with these numbers:\n"
                            "1. Addition\n"
                            "2. Subtraction\n"
                            "3. Multiplication\n"
                            "4. Division\n"
                            "Just enter the number "))
            while operation < 1 or operation > 4:
                operation = int(input("Must enter a number from the operations "))
            break
        except ValueError: 
            print("Must enter a number from the operations ")
    if operation == 1:
        add(a,b)
    elif operation == 2:
        while True:
            try:
                order = int(input(f"1. {a}-{b} or 2. {b}-{a}? "))
                while order < 1 or order > 2:
                    order = int(input("Enter a number from the order list "))
                if order == 1:
                    sub(a,b)
                elif order == 2:
                    sub(b,a)
                break
            except ValueError:
                print("Enter a number from the order list ")
    elif operation == 3:
        mul(a,b)
    elif operation == 4:
        while True:
            try:
                order = int(input(f"1. {a}/{b} or 2. {b}/{a}? "))
                while order < 1 or order > 2:
                    order = int(input("Enter a number from the order list "))
                if order == 1:
                    div(a,b)
                elif order == 2:
                    div(b,a)
                break
            except ValueError:
                print("Enter a number from the order list ")
    while True:
        repeat = input("Another calculation? ").strip().lower()
        if repeat == "yes":
            repeat = True
            break
        elif repeat == "no":
            repeat = False
            break
        else:
            print("Please enter yes or no.")