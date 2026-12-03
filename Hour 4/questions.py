"""while loop questions"""
# seperate each digit of a number and print it on the new line

a = 23456
while a > 0:
    print(a % 10)
    a = a // 10


a = int(input("enter number: "))
while a > 0:
    print(a % 10)
    a = a // 10

# accept number and reverse it

a = int(input("enter number: "))
rev = 0
while a > 0:
    rev = rev * 10 + a % 10
    a = a // 10

print(rev)

# check if the number is pallindromic

a = int(input("enter number: "))
rev = 0
while a > 0:
    rev = rev * 10 + a % 10
    a = a // 10

if rev == rev:
    print("the number is pallindromic")
else:
    print("the number is not a pallindromic")

# random number guessing game
import random

num = random.randint(1, 10)
tries = 0
while True:
    guess = int(input("enter your number: "))

    if num == guess:
        tries += 1
        print(f"you are right,you guess in {tries} tries")

        break
    elif num > guess:
        print("go for a little bigger")
        tries += 1
    elif num < guess:
        print("go for a little lower")
        tries += 1
    else:
        print("sorry number is wrong")
        tries += 1
