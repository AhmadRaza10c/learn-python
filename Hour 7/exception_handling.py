# exception is also known as error
# types of error
# print("hi"   "this is a syntax error"

# a=12
# if a ==12:
# print("hello")  this is an indentation error
# tab error is also an error


# other then these three,others are called exceptions
# a = int(input("enter nummber"))
# print(10 / a)   # by entering 0, this raise exception(ZeroDivisionError: division by zero)

# not handle this exception
a = int(input("enter nummber"))
try:
    print(10 / a)
except ZeroDivisionError:
    print("sorry you can't divide by zero")

print("i have done your division")

# another way:
a = int(input("enter nummber"))
try:
    print(10 / a)
except Exception as err:
    print(f"sorry there is an error as {err}")
else:
    print("good there is no error")
finally:
    print("i'll run run")

print("i have done your division")


# raise error

age = int(input("enter nummber"))
if age < 10 or age > 18:
    raise ValueError("your age must be between 10 and 18")
else:
    print("welcome to clg")

print("the class will start soon")
