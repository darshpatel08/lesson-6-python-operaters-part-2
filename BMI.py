print("welcome to bmi calculator!")
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in m: "))
bmi = weight / (height ** 2)
if bmi < 18.5:
    print("you are underweight!")
elif bmi < 24.9:
    print("you are normal!")
elif bmi < 29.9:
    print("you are overweight!")
elif bmi <=34.9:
    print("you are obese!")
else:
    print("you are mota")
    
