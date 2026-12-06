# merge two dicts

d = {1: 23, 2: 32, 3: 32, 4: 12}
d2 = {5: 45, 6: 34, 7: 75}


for i in d2:
    d[i] = d2[i]

print(d)

# sum of all values in a dict
d = {1: 23, 2: 32, 3: 32, 4: 12}
sum = 0
for i in d:
    sum = sum + d[i]
print(sum)

# count the frequency of each element in a list

a = [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4]
d = {}
for i in a:
    if i in d.keys():
        d[i] += 1
    else:
        d[i] = 1
print(d)

# combine two dicts by adding values for common keys

d = {1: 23, 2: 32, 3: 32, 4: 12}
d2 = {5: 45, 6: 34, 7: 75}

for i in d2:
    if i in d.keys():
        d[i] += d2[i]
    else:
        d[i] = d2[i]
print(d2)
