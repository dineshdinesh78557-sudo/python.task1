print(10+20+30)
print(10-20-30)
print(10*20*30)
print(20**3) #4p^3(2*2*2)

# Average of Three Numbers
# Take three numbers as input and find their average using arithmetic operators.
# Example:
# Input: 10, 20, 30 → Output: 20.0

add=10+20+30
average=add/3
print(average)

# Area of a Circle
# Use the formula area = 3.14 * r * r to calculate the area of a circle.

r = int(input("Enter the radius of the circle: "))
area = 3.14 * r * r
print("Area of the circle:", area)

# Simple Interest Calculator
# Formula: SI = (P * T * R) / 100
# Input: Principal, Time, Rate → Output: Simple Interest.

P =int(input("Enter Principal amount: "))
T = int(input("Enter Time (in years): "))
R = int(input("Enter Rate of interest: "))

SI = (P * T * R) / 100
print("Simple Interest:", SI)