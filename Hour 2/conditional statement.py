# conditional statement allows decision making by executing different blocks of code based on conditions

# task A < 10
# task B > 10
# if user number is greater then 10 then it'll get task but A and if number is less then ten than it'll get task B

# types of contotional statements:

# "if" statement:  execute if the condition is true

a = 13

if a > 10:
    print("i will do task A")

a = 9

if a > 10:
    print("i will do task A")  # if the value is less than 10 , then it'll print nothing

# "if else" statement : execute first if true and execute another if false

a = 13

if (
    a > 10
):  # if the condition is true than it will execute "i will do task A",and if the statement is false than it'll execute "i will do task B"
    print("i will do task A")
else:
    print("i will do task B")


a = 8

if (
    a > 10
):  # if the condition is true than it will execute "i will do task A",and if the statement is false than it'll execute "i will do task B"
    print("i will do task A")
else:
    print("i will do task B")

# by recieving number from user

number = int(input("enter your number:"))
if number >= 10:
    print("pass")
else:
    print("fail")

# "if elif else" statement: use to checks multiple conditions in sequence
# if,if condition is true it'll execute if statement,if it's wrong than
# python will go to elif condition and if it's also false than pyython will execute else condition/statement.
print("check your grades")
numbers = int(input("ernter your numbers: "))

if numbers >= 90:
    print("A grade")
elif numbers >= 80:
    print("B grade")
else:
    print("faiL")
