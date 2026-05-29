import math
number = float(input("Enter a number:"))

if number < 0:
    print("Square root of a negative number is not possible with real numbers")
else :
    sqrt_root = math.sqrt(number)
    print("Square root of number is", sqrt_root)
