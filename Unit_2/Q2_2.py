# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 2
# Question: 2.2

operations = 0

def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

def recursive_sum(nums):
    if not nums:
        return 0
    return nums[0] + recursive_sum(nums[1:])

def show_total(nums, label="Total"):
    return f"{label}: {sum(nums)}"

while True:
    print("\n1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive Sum")
    print("4. Data Pipeline")
    print("5. Exit")

    choice = input("Choice: ")

    try:
        if choice in ("1", "2"):
            n = int(input("Enter number (0-20): "))
            if not 0 <= n <= 20:
                continue
            if choice == "1":
                print([fibonacci(i) for i in range(n)])
            else:
                print(factorial(n))

        elif choice in ("3", "4"):
            nums = list(map(int, input("Enter numbers: ").split()))

            if choice == "3":
                print(recursive_sum(nums))
            else:
                clean = list(filter(lambda x: x >= 0, nums))
                print("Evens:", list(filter(lambda x: x % 2 == 0, clean)))
                print("Squares:", list(map(lambda x: x*x, clean)))
                print("Discounted:", list(map(lambda x: x*0.9, clean)))
                print(show_total(clean, label="Clean total"))

        elif choice == "5":
            break
        else:
            continue

        operations += 1
        print("Total operations:", operations)

    except ValueError:
        print("Invalid input")