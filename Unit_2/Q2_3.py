# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(ValueError):
    pass

history = []

while True:
    op = input("\nEnter +, -, *, /, power, sqrt, log, sin, cos, tan, history, exit: ")

    if op == "exit":
        break

    if op == "history":
        print(history)
        continue

    status = "Failed"

    try:
        a = float(input("Enter first number: "))

        if op in ("+", "-", "*", "/", "power"):
            b = float(input("Enter second number: "))

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            else:
                result = math.pow(a, b)

        elif op == "sqrt":
            if a < 0:
                raise NegativeSqrtError("Negative square root")
            result = math.sqrt(a)

        elif op == "log":
            result = math.log(a)

        elif op in ("sin", "cos", "tan"):
            funcs = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
            result = funcs[op](math.radians(a))

        else:
            raise ValueError("Invalid operation")

    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print("Error:", e)

    else:
        print("Result:", result)
        history.append((op, result))
        status = "Success"

    finally:
        print("Status:", status)