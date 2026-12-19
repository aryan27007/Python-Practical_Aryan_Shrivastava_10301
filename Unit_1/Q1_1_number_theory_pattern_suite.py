# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

def get_number(prompt):
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value <= 0:
            print("Number must be positive.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors = []
    d = 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
        if d * d > n and n > 1:
            factors.append(n)
            break
    return factors


def is_armstrong(n):
    digits = str(n)
    return sum(int(d) ** len(digits) for d in digits) == n


def is_palindrome(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


while True:
    print("\n1. Prime factors and prime check")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid")
    print("5. Reserved for future option")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

    if choice not in ("0", "1", "2", "3", "4", "5"):
        print("Invalid choice, try again.")
        continue

    if choice == "1":
        n = get_number("Enter a number: ")
        print("Prime factors:", prime_factors(n))
        print("Prime" if is_prime(n) else "Not prime")
    elif choice == "2":
        n = get_number("Enter a number: ")
        print("Armstrong" if is_armstrong(n) else "Not Armstrong")
        print("Palindrome" if is_palindrome(n) else "Not palindrome")
    elif choice == "3":
        a = get_number("First number: ")
        b = get_number("Second number: ")
        g = gcd(a, b)
        print("GCD:", g)
        print("LCM:", a * b // g)
    elif choice == "4":
        rows = get_number("Number of rows: ")
        for i in range(1, rows + 1):
            for _ in range(rows - i):
                print(" ", end=" ")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    elif choice == "5":
        print("This option is not available yet.")
        pass
    elif choice == "0":
        print("Goodbye.")
        break
