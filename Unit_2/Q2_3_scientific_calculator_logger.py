# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

import math


class NegativeSqrtError(Exception):
    pass


history = []


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log":
        return math.log(a)
    if op == "sin":
        return math.sin(math.radians(a))
    if op == "cos":
        return math.cos(math.radians(a))
    if op == "tan":
        return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")


single_input = {"sqrt", "log", "sin", "cos", "tan"}
valid_ops = {"add", "sub", "mul", "div", "pow"} | single_input

while True:
    print("\nOperations: add sub mul div pow sqrt log sin cos tan | history | quit")
    op = input("Operation: ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for entry in history:
            print(entry)
        continue

    status = "OK"
    try:
        if op not in valid_ops:
            raise ValueError("Unknown operation.")
        a = float(input("First value: "))
        b = None if op in single_input else float(input("Second value: "))
        result = calculate(op, a, b)
    except ValueError as err:
        status = "ValueError"
        print("Value error:", err)
    except ZeroDivisionError:
        status = "ZeroDivisionError"
        print("Cannot divide by zero.")
    except OverflowError:
        status = "OverflowError"
        print("Result is too large.")
    except NegativeSqrtError as err:
        status = "NegativeSqrtError"
        print(err)
    else:
        print("Result:", result)
        history.append({"op": op, "inputs": (a, b), "result": result})
    finally:
        print(f"Audit: status={status}, valid calculations stored={len(history)}")
