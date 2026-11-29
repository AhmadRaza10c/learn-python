# operators questions
# add 20,40 and 60 in variable a


a = 20

a = a + 20

a = a + 40

a = a + 60  # it solves through the reasigning
print(a)

# answers in true and false

print(132 > 143)  # answer is false
print((456 == 456) != (235 == 236))
print(12 > 10 or 45 == 56 or 69 > 70 or 15 != 13)
print(True and bool(0))


# conditional statements questions:

# 1: accept two numbers at print the greatest between them
print("greates number")
num1 = int(input("enter first number:"))
num2 = int(input("enter second number:"))
if num1 > num2:
    print("number 1 is greater")
elif num1 == num2:
    print("numbers are equal")
else:
    print("number 2 is greater")

# 2: greetings on the basis of genders

gender = input("please enter your gender:")
if gender == "male":
    print("good morning sir")
elif gender == "female":
    print("good morning mam")
else:
    print("please enter your gender")

# 3: accept an integer and check wether it's even or odd
number = int(input("please enter your number: "))
if number % 2 == 0:
    print("number is even")
else:
    print("number is odd")

# 4: accept ame and age from use and check wether he is valid voter or not

name = input("enetr your name :")
age = int(input("enter your age :"))
if age >= 18:
    print(f"{name},you are a valid voter")
else:
    print(f"{name}, you are not a valid voter")

# 5 : accept year and check if it  is leap year or not
year = int(input("please enter year :"))
if year % 4 == 0:
    print("this is a leap year")
else:
    print("this is not a leap year")
