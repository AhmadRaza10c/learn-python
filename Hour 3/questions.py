# if-elif ladder question : we can make a ladder using if-elif until we get the true condition
# question is take the input of the temperature ad tell the condition of temperature using if-elif ladder

temperature = int(input("enter yhe temperature in celsius :"))
if temperature < 0:
    print("freezing cold")
elif temperature >= 0 and temperature < 10:
    print("very cold")
elif temperature >= 10 and temperature < 20:
    print("cold")
elif temperature >= 20 and temperature < 30:
    print("pleasant")
elif temperature >= 30 and temperature <= 40:
    print("hot")
else:
    print("very hot")


# #for loop questions:
# #1: accept an integer and print hello world n times
n = int(input("enter number: "))
for i in range(n):
    print("hello world")

# # 2: print natural number upto n.
n = int(input("enter number: "))
for i in range(1, n + 1, 1):
    print(i)

# 3: reverse for loop print n to 1
n = int(input("enter number: "))
for i in range(n, 0, -1):
    print(i)

# 4: take a number and print its table

n = int(input("enter number: "))
for i in range(n, n * 10 + 1, n):
    print(i)

n = int(input("enter number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# 5: sum upto n numbers
n = int(input("enter number: "))

sum = 0
for i in range(1, n + 1):
    sum = sum + i

print(f"the sum is {sum}")

# 6 : factorial of a number

n = int(input("enter number: "))

fact = 1
for i in range(1, n + 1):
    fact = fact * i
print(f"the factorial is {fact}")

# 7 : print sum of all even and odd numbers in a range saprately
n = int(input("enter number :"))
even = 0
odd = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + i
    else:
        odd = odd + i
print(f"your even and odd sum are {even},{odd}")


# 8 : print all the factor of a number
n = int(input("enter number :"))
for i in range(1, n + 1):
    if n % i == 0:
        print(i)


# 9: check if a number is a perfect or not
n = int(input("enter number :"))
sum = 0
for i in range(1, n):
    if n % i == 0:
        sum = sum + i

if sum == n:
    print("perfect number")
else:
    print("not a perfect number")

print(sum)

# 10: check wether the number is prime or not

n = int(input("enter number :"))
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count = count + 1

if count == 2:
    print("prime number")
else:
    print("not prime number")


print(count)

# 11: reverse a string without using in built function

a = "ahmadraza"
b = ""
for i in range(len(a) - 1, -1, -1):
    b = b + a[i]
print(b)

# 12 : check pallindrome string
a = input("enter name: ")
b = ""
for i in range(len(a) - 1, -1, -1):
    b = b + a[i]

if b == a:
    print("name is pallindrome")
else:
    print("name is not pallindrome")

# 13 : count all letter,digit,specialsymbol


str1 = input("rnter string: ")
char = 0
dig = 0
spchr = 0
for i in str1:
    if i.isdigit():
        dig += 1
    elif i.isalpha():
        char += 1
    else:
        spchr += 1

print(
    f"the digits are {dig} \nthe alphabets are {char} \nthe special character are {spchr}"
)
