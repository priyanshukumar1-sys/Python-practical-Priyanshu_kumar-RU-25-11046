# Name: Priyanshu Kumar
# ERP/Roll No.: RU-25-11046
# Unit: 2 | Question: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def log_operation(message, detail=""):
    global operations
    operations += 1
    print(message, detail)

def main():
    global operations
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive sum  4 Binary search")
        print("5 Data pipeline  6 Scope/default/keyword demo  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                n = int(input("n (0-30): "))
                if not 0 <= n <= 30: raise ValueError("Use n from 0 to 30.")
                log_operation("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Non-negative n: "))
                if n < 0 or n > 900: raise ValueError("Use n from 0 to 900.")
                log_operation("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(float, input("Numbers separated by spaces: ").split()))
                log_operation("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Sorted numbers separated by spaces: ").split()))
                target = int(input("Target: "))
                log_operation("Index:", binary_search(values, target))
            elif choice == "5":
                values = list(map(float, input("Numbers separated by spaces: ").split()))
                clean = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, clean))
                squared = list(map(lambda x: x ** 2, evens))
                discounted = list(map(lambda x: round(x * 0.90, 2), squared))
                log_operation("Clean:", clean)
                print("Even:", evens, "| Squared:", squared, "| 10% discounted:", discounted)
            elif choice == "6":
                def demo(name="Student", *, course="Python"):
                    local_status = f"{name} studies {course}"
                    return local_status
                log_operation("Default argument:", demo())
                log_operation("Keyword arguments:", demo(name="Priyanshu", course="AI/ML"))
                print("Global operation counter:", operations)
            elif choice == "0":
                print("Total operations:", operations)
                break
            else:
                print("Invalid choice. Try again.")
        except (ValueError, RecursionError) as error:
            print("Input/error:", error)

if __name__ == "__main__":
    main()
