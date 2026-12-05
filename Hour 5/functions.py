# functions are block of code that can be execute whenever we want

# print is a built-in function
print("hi")  # print is built in  function,
# there are multiple built in functions in python,but we can also create
# our own functions
# so,to create our own function we use define key word


def hello():  # this is ouw own function
    print("this is a hello function")


# function can't run until we call it
hello()  # this is we are calling a function


# i can even create e function of my name
def ahmad():
    print("my name's functions")


ahmad()
# now we go on parameters and arguments of a function
# parameters : these are like variables that are listing inside a function defination
# arguments : these are the values that are passed to parameter when we call it


def ahmadraaza(a, b):
    print(f"the sum is {a + b}")


ahmadraaza(10, 20)


# tyoes of arguments
# 1 : positional agruments:
def add(a, b):
    print(f"thse sum is {a + b}")


add(123, 23)


# keyword arguments:
def introduce(name, age):
    print(f"your name is {name} and your age is {age}")


introduce(age=18, name="ahmd")


# default arguments:


def great(a, b=45):
    print(f"the sum is {a + b}")


great(46)


# simple question: check if the string is pallindrome or not


def pallindrome(st):
    rev = ""
    for i in range(len(st) - 1, -1, -1):
        rev = rev + st[i]

    if rev == st:
        print("string is pallindrome")
    else:
        print("not a pallindrome")


pallindrome("nama")

pallindrome("naman")
pallindrome(input("enter string"))


# return and print function:
def hi():
    return "how are you"


print(hi())
