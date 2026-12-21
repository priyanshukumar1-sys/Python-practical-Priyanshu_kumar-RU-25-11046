# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 2 | Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1": return a + b
    if choice == "2": return a - b
    if choice == "3": return a * b
    if choice == "4": return a / b
    if choice == "5": return a ** b
    if choice == "6":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(a)
    if choice == "7":
        if a <= 0: raise ValueError("Log input must be positive.")
        return math.log(a)
    if choice == "8": return math.sin(math.radians(a))
    if choice == "9": return math.cos(math.radians(a))
    raise ValueError("Invalid operation.")

while True:
    print("\n1 +  2 -  3 *  4 /  5 power  6 sqrt  7 log  8 sin  9 cos  0 exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    try:
        a = float(input("First value: "))
        b = float(input("Second value: ")) if choice in {"1", "2", "3", "4", "5"} else None
        result = calculate(choice, a, b)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except (ValueError, NegativeSqrtError) as error:
        print("Error:", error)
    except OverflowError:
        print("Error: result is too large.")
    else:
        history.append({"operation": choice, "result": result})
        print("Result:", result)
    finally:
        print("Audit: calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
