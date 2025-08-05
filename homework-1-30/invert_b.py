def invert_b_r21(digits,b):
    # Treats `digits' as a right to left reading of the digits of
    # an integer in base `b'.  Returns the integer."""

    num = 0
    power = 0

    for x in digits:
        num += x * pow(b, power)
        power += 1

    return num

# Test
print(4 == invert_b_r21([1,1],3))
print(100 == invert_b_r21([0,0,1],10))
print(257 == invert_b_r21([1,0,0,0,0,0,0,0,1],2))
print(33 == invert_b_r21([0,3],11))
print(33 == invert_b_r21([3,1,1],5))
