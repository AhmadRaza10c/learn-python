# write data in the structured way is knowwn as data structure
# to add multiple values on variable is also known as data structure
# 4 in built data structures:

# list:
# powers or keywords of list
# mutability : we can make changes in list after creation
# a = [12, 13, 14, 15]
# dplicat: it also add teh duplicate values
# a = [12, 13, 14, 15, 16, 12, 12]

# hytrogenus: we can save multiple data types in a list
# a = [12, 13, 14, 15, 16, 12, 12,True,prrint()]
# ordered:we can access elements of a list using index

# lists basics

a = [12, 13, 14, 15, 16, 12, 12]
# string indexing and slicing:
a = "hello"
print(a[::])
# we can aslo do string indexing and slicing inside a list

a = [12, 13, 14, 15, 16, 45.6, True, print()]
print(a[5])
print(a[-2])
print(a[0:6])

# lsit traversing  : it is same as string traversing
# it has two way
# 1st : using index
a = [12, 13, 14, 15, 16]
for i in range(len(a)):
    print(a[i])
# 2nd : directly on values
a = [12, 13, 14, 15, 16]
for i in a:
    print(i)


# List methods

l = [1, 2, 3, 4, 5, 6]
l.append(9)
l.append(8)
l.insert(0, 0)
l.extend([23, 4])
l.pop(9)
print(l)
