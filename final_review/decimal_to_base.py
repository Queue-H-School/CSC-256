def decimal_to_base(decimal, base):
    num = ""
    while decimal > 0:
        num = str(decimal % base) + num
        decimal = decimal // base
    return num

decimal = 10
base = 7
print(f"{decimal} in base {base} is {decimal_to_base(decimal, base)}")
decimal = 131
base = 2
print(f"{decimal} in base {base} is {decimal_to_base(decimal, base)}")
decimal = 8
base = 3
print(f"{decimal} in base {base} is {decimal_to_base(decimal, base)}")