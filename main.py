def divide(weight, height):
    return weight/height*703
 
weight=int(input("Enter your weight in lbs"))
height=int(input("Enter  your height in inches"))
BMI=(weight/height)*703
print("BMI:", divide(weight,height)*703)