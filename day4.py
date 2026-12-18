# Write a program that calculates the final price of an item after
# applying a 10% discount, then adding
# 18% tax on the discounted price. Input: price = 1000 Output: 1062

price = 1000
discount = price - (price * 0.10)
final = discount + (discount * 0.18)
print(int(final))
