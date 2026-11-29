# operator are symbols that perform operation on variables and values

# arithmetic operation : to perform mathematic
# 7 tyes of operators are(+,-,*,/,%,//,**)

a = 12
b = 13
print(a + b)

print(b - a)

print(a * b)

print(b / a)

# floor devision : the answer will be convert into integar

print(b // a)

# exponential

print(a**b)

print(b % a)


# python follows bodmas rule

print(12 + 8 * 5 / 6)


# Assignment Operators : use to assign values to the variables

a = 87
#
# comppound assignment operations
a = 12
print(a + 20)
a = a + 20  # reassign value
print(a)
a = a + 40  # reassign value

print(a)
# compound assignment operator use like this
# with add
a = 20
a += 20
a += 40
a += 60
print(a)
# with sub
a = 20
a -= 20
a -= 40
a -= 60
print(a)
# with multiply
a = 20
a *= 20
a *= 40
a *= 60
print(a)

# so as per name the compound assignment operator is made by all arthematic operations alongside assignment operator


# comparison operator : use to compare two values
# always give answer in true and false
# 6 types of comparison oerator(<,>,<=,>=,==,!=)
a = 13
b = 12
print(a == b)
print(a != b)
print(a < b)
print(a > b)
print(a <= b)
print(a >= b)

# comparison operator will work with string too base on their ascii code
print(ord("A"))
print(ord("B"))
print("A" > "B")
print("ACE" == "BCD")


# Logical Operators : use to combine multiple conditions
# three types of logical operators are (and,or,not)
# and (everything should be true)
print(123 > 100 and 34 == 34 and 45 > 30)
# or (any one should be true then the answer is true)
print(123 > 100 or 34 != 34 or 45 < 30)
# not ()
