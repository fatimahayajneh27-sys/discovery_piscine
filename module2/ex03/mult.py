#!/usr/bin/env python3

first = float(input("Enter the first number:\n"))
second = float(input("Enter the second number:\n"))
result = first * second

print(f"{first:g} x {second:g} = {result:g}")
if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is positive and negative.")
