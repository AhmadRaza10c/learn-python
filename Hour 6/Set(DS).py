# set :
# set is look like this

s = {1, 2, 3, 4, 5}

# set powers:
# mutable:set is mutable like list
s = {1, 2, 3, 4, 5}
s.add(12)
print(s)

# no duplication :set is uique no duplicate
s = {1, 2, 3, 4, 5}
print(s)  # output = {1, 2, 3, 4, 5} it ignores duplicate values

# unordered : sets don't have index values
# hetrogenous : sets is semi-hetrogenous like it store string,numbers,tuple but not everything

# hash function in set

b = hash("Hello")  # set use hash to store values
print(b)
c = hash((1, 2, 3))
print(c)


# set traversing : because set have not index so it cannot be traversed
s = {1, 2, "hello", 9, 8, 7, 3, 4, 5}

for i in s:  # traversing just can be done through this
    print(i)

# set methods:
s = {1, 2, 3, 4, 5}
s.add(7)
s.remove(5)
s.pop()
print(s)

# vien diagram :
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

s = a.union(b)
print(s)
s = a.intersection(b)
print(s)
