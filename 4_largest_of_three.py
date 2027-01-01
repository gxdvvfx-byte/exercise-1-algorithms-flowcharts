# Exercise 1.4: Largest of three
# Read three numbers and print the largest one.

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
c = float(input("Enter the third number: "))

largest = a
if b > largest:
    largest = b
if c > largest:
    largest = c

print(f"Largest number: {largest}")
