def div_mod(m,n):
    if n == 0:
        raise ValueError
    if n > 0:
        return m // n, m % n
    else:
        q,r = m // n, m % n
        if r < 0:
            r -= n
            q += 1
        return q,r


print(div_mod(25,6))
print(div_mod(-25,6))
print(div_mod(25,-6))
print(div_mod(-26,-6))
