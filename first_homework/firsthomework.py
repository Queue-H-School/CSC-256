import random

rn = random.randrange(1, 1000)
filename = f"spreadsheet{rn:03d}.csv"
with open(filename, "w") as f:
    f.write("customer id,loyalty balance,attitude\n")
    f.write("1200,97.49,Good\n")
    f.write("1201,5.44,Bad\n")

print(f"Find and view {filename}")