# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

operations_count = 0


def track():
    global operations_count
    operations_count += 1


def fibonacci(n):
    track()
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def list_sum(values):
    track()
    if not values:
        return 0
    return values[0] + list_sum(values[1:])


def binary_search(values, target, low, high):
    track()
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if values[mid] < target:
        return binary_search(values, target, mid + 1, high)
    return binary_search(values, target, low, mid - 1)


def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_message = f"{greeting}, {name}{punctuation}"
    return local_message


def read_list():
    raw = input("Enter numbers separated by spaces: ")
    return [float(x) for x in raw.split()]


while True:
    print("\n1. Recursive functions")
    print("2. Default/keyword arguments and scope")
    print("3. Lambda, filter and map pipeline")
    print("0. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        n = int(input("Enter n: "))
        print("Fibonacci series:", [fibonacci(i) for i in range(n)])
        print("Factorial:", factorial(n))
        nums = sorted(int(x) for x in input("Enter integers for sum/search: ").split())
        print("Recursive sum:", list_sum(nums))
        target = int(input("Search for: "))
        idx = binary_search(nums, target, 0, len(nums) - 1)
        print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "")
    elif choice == "2":
        print(greet("Vaibhav"))
        print(greet("Vaibhav", "Welcome"))
        print(greet(name="Vaibhav", punctuation="."))
        print(greet(punctuation="?", greeting="Hey", name="Vaibhav"))
    elif choice == "3":
        data = read_list()
        discount = float(input("Discount percent: "))
        no_negatives = list(filter(lambda x: x >= 0, data))
        evens = list(filter(lambda x: x % 2 == 0, no_negatives))
        discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), no_negatives))
        squared = list(map(lambda x: x ** 2, no_negatives))
        print("Without negatives:", no_negatives)
        print("Even values:", evens)
        print("Discounted values:", discounted)
        print("Squared values:", squared)
    elif choice == "0":
        print("Total operations executed:", operations_count)
        break
    else:
        print("Invalid choice.")
