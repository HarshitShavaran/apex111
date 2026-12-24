# Write a program that takes weight (kg) and height (m), computes BMI = weight / height^2, and categorizes
#  it  as Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9), or Obese (30+) using nested if-else.

bmi = float(input("Enter BMI: "))

if bmi < 18.5:
    category = "Underweight"
else:
    if bmi < 25:
        category = "Normal"
    else:
        if bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

print(category)
