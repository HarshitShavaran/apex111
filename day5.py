# Write a program that prints the boolean result of checking whether a 
# withdrawal amount is positive AND does not exceed the account balance 
# -- print the True/False result directly, no message or branching 
# needed. Input: balance=5000, amount=3000  Output: True

balance = float(input("enter account balance: "))
amount = float(input("enter withdrawal amount: "))
print(amount > 0 and amount <= balance)

