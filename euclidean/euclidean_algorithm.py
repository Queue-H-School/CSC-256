import math

def euclidean (a, b):

    # make positive
    a = abs(a)
    b = abs(b)

    # order correctly
    if (a < b):
        temp = b
        b = a
        a = temp

    # base case
    if (b == 0):
        return a

    return euclidean(b, a % b)

# tests
a = -6
b = 3
print(euclidean(a, b))

a = -9
b = -7
print(euclidean(a, b) == math.gcd(a, b))

a = 12
b = -23
print(euclidean(a, b))

a = 55
b = 34
print(euclidean(a, b) == math.gcd(a, b))

a = 12
b = 81
print(euclidean(a, b) == math.gcd(a, b))

a = 0
b = 0
print(euclidean(a, b) == math.gcd(a, b))

a = 82864190736
b = 72703697742
print(euclidean(a, b))

a = 8463222213759
b = 10930999989069
print(euclidean(a, b))

a = 789453119
b = 772102501
print(euclidean(a, b))

a = 42042029462986865172
b = 28738031694605051954247848741
print(euclidean(a, b))

a = 35
b = 21
print(euclidean(a, b) == math.gcd(a, b))

a = 4897
b = 1512
print(euclidean(a, b) == math.gcd(a, b))

a = 25395841
b = 7841232
print(euclidean(a, b) == math.gcd(a, b))

a = 683010832983553
b = 210886751099808
print(euclidean(a, b) == math.gcd(a, b))

a = 494034840033011731567592755201
b = 152538433233289589333023831872
print(euclidean(a, b) == math.gcd(a, b))
