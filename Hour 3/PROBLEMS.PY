# 1 se 10 tak print karo. range() ka use karo.

n = int(input("enter number : "))
for i in range(1, n + 1):
    print(i)

# 2 : Apna naam print karo, har character alag line par. (String par loop chalao)

n = "ahmadraza"
for i in range(len(n)):
    print(n[i])

# 3: Ek number input lo aur uska table print karo.

n = int(input("Enter Number : "))
for i in range(1, 11):
    print(f"{n} * {i} = {n * i}")

# 4 : 1 se 100 tak ke saare numbers ka sum nikalo

n = 100
total = 0
for i in range(1, n + 1):
    total = total + i

print(total)

# 5 : Ek number input lo aur uska factorial nikalo.

n = int(input("Enter Number : "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i

print(fact)

# 6 : 1 se 50 tak ke sirf even numbers print karo. Do tarah se karo: if laga kar, aur range() ka step use kar ke

n = 50
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)

for i in range(2, n + 1, 2):
    print(i)

# 7 : Ek list [12, 45, 7, 89, 23, 56] di hui hai. Loop se sabse bada number dhoondo.

n = [12, 45, 7, 89, 23, 56]
big = n[0]
for i in n:
    big = max(big, i)

print(big)

# 8 : Ek string input lo aur count karo us mein kitne vowels (a, e, i, o, u) hain.

char = input("enter string :")
count = 0
for ch in char.lower():
    if ch in "aeiou":
        count += 1

print(count)
