# BMI Calculator

name = input("Enter your name: ")
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

bmi = weight / (height ** 2)

print("Hello", name)
print("Your BMI is:", round(bmi, 2))

if bmi < 18.5:
    print("You are underweight. Consider increasing healthy calorie intake.")
elif bmi < 25:
    print("You have a normal weight. Keep maintaining a balanced diet.")
elif bmi < 30:
    print("You are overweight. Consider regular exercise and balanced meals.")
else:
    print("You are obese. Consult a healthcare professional.")
