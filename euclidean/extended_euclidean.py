def extended_euclidean(m, n):
    if n > m :
        temp = m
        m = n
        n = temp

    matrix = [[m, 1, 0], [n, 0, 1]]

    while matrix[1][0] != 0:
        print(matrix)

        # divide m by n
        q = matrix[0][0] // matrix[1][0]

        # subtract q times second row from first row
        for i in range (0, 3):
            matrix[0][i] -= (q * matrix[1][i])

        # swap rows
        temp = matrix[0]
        matrix[0] = matrix[1]
        matrix[1] = temp

    return matrix[0]


# tests
print(f"{extended_euclidean(7, 13)}\n")
print(f"{extended_euclidean(2, 12)}\n")
print(f"{extended_euclidean(18, 20)}\n")
print(f"{extended_euclidean(34, 30)}\n")
print(f"{extended_euclidean(51, 53)}\n")
print(f"{extended_euclidean(51, 101)}\n")