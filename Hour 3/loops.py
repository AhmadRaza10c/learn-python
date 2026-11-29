# loops allow s to execute value for multiple time
# for loop : work on base of number or range

# range function: use for,for loop

a = range(1, 20, 1)
for i in a:
    print(i)

for i in range(100):
    print("hii")

for i in range(20, 46):
    print(i)
# # reverse loop
for i in range(16, 1, -1):
    print(i)

for i in range(-5, -16, -1):
    print(i)

# print a table:
for i in range(5, 51, 5):
    print(i)

for i in range(7, 71, 7):
    print(i)

# get number from user and make table of that number
n = int(input("enter number table you want: "))
for i in range(n, n * 10 + 1, n):
    print(i)

# loop for string
# how for loop work in string
# it has two ways:1.using indexing,iterating directly
# indexing:
a = "ahmadraza"
for i in range(0, 8, 1):
    print(a[i])

a = "ahmadraza is learning python"
print(len(a))
for i in range(len(a)):
    print(a[i])

# directly iterating:
a = "ahmadraza is learning python"
for i in a:
    print(i)


# break continue loop

for i in range(1, 21):
    if i == 15:
        break
    print(i)

for i in range(1, 21):
    if i == 15:
        continue
    print(i)

for i in range(1, 25):
    if i == 15:
        print("break statement is execute")
        break
    print(i)
else:
    print("break statement is not executed")

for i in range(1, 25):
    if i == 40:
        print("break statement is execute")
        break
    print(i)
else:
    print("break statement is not executed")

# while loop : work on base of condition
