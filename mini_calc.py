print("-=>==[MINI CALCULATOR]==<=-")
try:
    a, b, c = input("Enter Expression: ").strip().split()
    a, c = float(a), float(c)
    if b == "+":
        print(f"Sum: {a+c}")
    elif b == "-":
        print(f"Difference: {a-c}")
    elif b == "*":
        print(f"Product: {a*c}")
    elif b == "/":
        print(f"Quotient: {a/c}")
    elif b == "%":
        print(f"Reminder: {a%c}")
    elif b == "^" or b == "**":
        print(f"Power: {a**c}")
    else:
        print("Invalid Syntax!")
except ZeroDivisionError:
    print("Cannot devide by Zero!")
except ValueError:
    print("Enter expression with only numbers;\n" "Like: x + y")
