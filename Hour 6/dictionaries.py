# dictionaries:
d = {}
print(type(d))

d = {1: "hello", 2: 47}
print(d)

# powers:
# dictionaries are mutable:
d = {1: "hello", 2: 47}

# duplication : keys must be unique but the values can be duplicate
d = {1: "hello", 2: 47, 6: 47}

# orders: dict follow insertion follow
# heterogeneous


# dict working:
d = {1: "hello", 2: 47}
print(d[1])

# crud
d = {1: "hello", 2: 47}
d[1] = 1000
d[3] = 1000
print(d)

# traversing
d = {1: 1000, 2: 47, 3: 1000}
for i in d:
    print(d[i])


d = {1: 1000, 2: 47, 3: 1000}
for i in d.values():
    print(i)

# dict methods:

d = {1: 1000, 2: 47, 3: 1000}
print(d.values())
# shallow copy

d = {1: 1000, 2: 47, 3: 1000}
d2 = d.copy()
d2[4] = 100
print(d2)


d = {1: 1000, 2: 47, 3: 1000}
d2 = d.get(2)
print(d2)
print(d.items())
