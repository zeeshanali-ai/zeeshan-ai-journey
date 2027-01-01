a = 20
b = 10
c = a
a = b
b = c
print("Method-1 - The value of a is: ", a)
print("Method-1 - The value of b is: ", b)
print("Method-1 - The value of c is: ", c)

a = 20
b = 10
a, b = b, a
print("Method-2 - The value of a is: ", a)
print("Method-2 - The value of b is: ", b)