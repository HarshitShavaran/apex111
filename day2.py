# Write a program to swap the values of two variables using a third (temporary) variable.
#  Input: a = 5, b = 10  Output: a = 10, b = 5

a = 5
b = 10
temp = a
a = b
b = temp
print(f"a = {a}, b = {b}")

