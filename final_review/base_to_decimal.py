def base_to_decimal(base_numbers, base):
    num = 0
    power = 0
    for x in reversed(base_numbers):
        num += x * pow(base, power)
        power += 1

    return num

base_numbers = [5, 6, 3, 2]
base = 7
print(f"{base_numbers} in base {base} is {base_to_decimal(base_numbers, base)} in base 10")

base_numbers = [1, 0, 1, 0]
base = 2
print(f"{base_numbers} in base {base} is {base_to_decimal(base_numbers, base)} in base 10")

base_numbers = [15, 15]
base = 16
print(f"{base_numbers} in base {base} is {base_to_decimal(base_numbers, base)} in base 10")

base_numbers = [3, 6, 8, 2, 1]
base = 9
print(f"{base_numbers} in base {base} is {base_to_decimal(base_numbers, base)} in base 10")