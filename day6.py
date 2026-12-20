# Write a program to find and print the largest of three given numbers using nested if-else. 
# Input: 4 9 6  Output: 9

nums = []
while len(nums) < 3:
    user_input = input(f"Enter number {len(nums) + 1} (or remaining numbers separated by space): ")
    nums.extend(map(int, user_input.split()))

a, b, c = nums[0], nums[1], nums[2]

if a >= b:
    if a >= c:
        print("Largest number:", a)
    else:
        print("Largest number:", c)
else:
    if b >= c:
        print("Largest number:", b)
    else:
        print("Largest number:", c)
