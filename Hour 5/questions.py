# print positive and negative elements of a list


l = [12, 34, 56, -43, -65, -21]
print("positive elemens are:")
for i in l:
    if i >= 0:
        print(i)
print("negative elements are")
for i in l:
    if i < 0:
        print(i)


# mean of list  elements

l = [126, 327, 374, 346, 862]
sum = 0

for i in l:
    sum = sum + i
print(sum)
print(sum / len(l))


# find the greatest element and print index

l = [23, 43, 87, 122, 63, 98, 86]

largest = l[0]
index = 0
for i in range(len(l)):
    if l[i] > largest:
        largest = l[i]
        index = i
print(f"{largest},{index}")

# find the second greates element

l = [23, 43, 87, 122, 63, 98, 86]
largest = l[0]
seclargest = l[0]
for i in l:
    if i > largest:
        seclargest = largest
        largest = i
    elif seclargest < i:
        seclargest = i

print(f"{seclargest},{largest}")


# check if list is sorted or not
l = [12, 13, 14, 15, 16]
for i in range(len(l) - 1):
    if l[i] < l[i + 1]:
        continue
    else:
        print("your list is not sorted")
        break
else:
    print("your list is sorted")
