# Name: Nitish Kumar Rajak
# ERP_ID: RU-25-10914
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n1. Prime Check and Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        try:
            n = int(input("Enter a positive integer: "))
            if n < 1:
                print("Enter a number greater than zero.")
                continue

            factors = []
            temp = n

            for i in range(2, n + 1):
                while temp % i == 0:
                    factors.append(i)
                    temp //= i

            print("Prime factors:", factors)
            print("Prime number:", n > 1 and factors == [n])

        except ValueError:
            print("Please enter an integer.")

    elif choice == "2":
        try:
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Enter a non-negative number.")
                continue

            s = str(n)
            total = sum(int(d) ** len(s) for d in s)
            print("Armstrong:", total == n)
            print("Palindrome:", s == s[::-1])

        except ValueError:
            print("Please enter an integer.")

    elif choice == "3":
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            gcd = math.gcd(a, b)
            lcm = abs(a * b) // gcd if gcd else 0
            print("GCD:", gcd)
            print("LCM:", lcm)

        except ValueError:
            print("Please enter integers.")

    elif choice == "4":
        try:
            rows = int(input("Enter number of rows: "))
            if rows < 1:
                print("Enter a positive number.")
                continue

            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()

        except ValueError:
            print("Please enter an integer.")

    elif choice == "5":
        pass

    elif choice == "6":
        print("Program ended.")
        break

    else:
        print("Invalid choice.")
        continue