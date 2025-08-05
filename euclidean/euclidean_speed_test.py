import math

def euclidean_speed_test (a, b):
    divisions = 0

    # make positive
    a = abs(a)
    b = abs(b)

    # order correctly
    if (a < b):
        temp = b
        b = a
        a = temp

    while(b != 0):
        a, b = b, a % b
        divisions += 1

    return a, divisions


# test
print(euclidean_speed_test (68, 21))
print(euclidean_speed_test (4897,1512))
print(euclidean_speed_test (25395841,7841232))
print(euclidean_speed_test (683010832983553,210886751099808))
print(euclidean_speed_test (494034840033011731567592755201,152538433233289589333023831872))