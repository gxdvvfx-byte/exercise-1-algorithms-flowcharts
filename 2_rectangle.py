# Exercise 1.2: Rectangle
# Read the length and width, then print the area and the perimeter.

length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

area = length * width
perimeter = 2 * (length + width)

print(f"Area: {area}")
print(f"Perimeter: {perimeter}")
