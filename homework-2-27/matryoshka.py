def matryoshka(n):
    print(f"Opening doll number {n}.")
    if n <= 0:
        print("Nothing in here.")
    else:
        print("Another doll, let's open it!")
        matryoshka(n-1)
    print(f"Putting doll number {n} back together")

matryoshka(5)
