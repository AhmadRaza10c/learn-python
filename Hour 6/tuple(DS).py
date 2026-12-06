# tuple

# powers
# immutable: you can not change the values of tuple
# a = (1, 2, 3, 4, 5)
# a[0] = 12
# error : TypeError: 'tuple' object does not support item assignment
# duplicates : yes you can store duplicaate values like list

a = (1, 2, 3, 4, 5, 5, 5, 5)
print(a)

# ordered : tuple can accessed by indexs
a = (1, 2, 3, 4, 5, 5, 5, 5)
print(a[0], a[1])

# hetrogenous : store multiple types of data

a = (1, 2, 3, 4, 5.4, True, print())
print(a)


# traversing : tuples are traversed in the same way as lists are
a = (1, 2, 3, 4, 5)
for i in range(len(a)):
    print(a[i])


a = (1, 2, 3, 4, 5)
for i in a:
    print(i)

# methods : some methods are

a = (1, 2, 3, 4, 5, 5, 5, 5)
index = a.index(5)
count = a.count(5)
print(index)
print(count)


# tuple unpacking :
a, b, c, d = (1, 2, 3, 4)
print(a, b, c, d)
