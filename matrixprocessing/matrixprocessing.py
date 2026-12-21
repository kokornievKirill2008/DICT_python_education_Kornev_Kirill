def read_matrix():
    n, m = map(int, input("Enter matrix size: ").split())
    matrix = []

    print("Enter matrix:")
    for _ in range(n):
        matrix.append(list(map(float, input().split())))

    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{x:g}" for x in row))


def add_matrices(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        return None

    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def multiply_constant(matrix, constant):
    return [[x * constant for x in row] for row in matrix]


def multiply_matrices(a, b):
    if len(a[0]) != len(b):
        return None

    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose_matrix(matrix, choice):
    n, m = len(matrix), len(matrix[0])

    if choice == 1:
        return [[matrix[i][j] for i in range(n)] for j in range(m)]
    if choice == 2:
        return [[matrix[n - 1 - i][m - 1 - j]
                 for i in range(n)] for j in range(m)]
    if choice == 3:
        return [row[::-1] for row in matrix]
    if choice == 4:
        return matrix[::-1]


def determinant(matrix):
    n = len(matrix)

    if n != len(matrix[0]):
        return None
    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    result = 0
    for j in range(n):
        minor = [[matrix[i][k] for k in range(n) if k != j]
                 for i in range(1, n)]
        result += (-1) ** j * matrix[0][j] * determinant(minor)

    return result


def inverse_matrix(matrix):
    n = len(matrix)
    det = determinant(matrix)

    if det is None or abs(det) < 1e-10:
        return None

    if n == 1:
        return [[1 / det]]

    cofactors = []
    for i in range(n):
        row = []
        for j in range(n):
            minor = [[matrix[r][c] for c in range(n) if c != j]
                     for r in range(n) if r != i]
            row.append((-1) ** (i + j) * determinant(minor))
        cofactors.append(row)

    return [[cofactors[j][i] / det for j in range(n)]
            for i in range(n)]


while True:
    print("\n1. Add matrices")
    print("2. Multiply matrix by a constant")
    print("3. Multiply matrices")
    print("4. Transpose matrix")
    print("5. Calculate a determinant")
    print("6. Inverse matrix")
    print("0. Exit")

    choice = input("Your choice: > ")

    if choice == "0":
        break

    elif choice == "1":
        print("Enter first matrix:")
        a = read_matrix()
        print("Enter second matrix:")
        b = read_matrix()
        result = add_matrices(a, b)

    elif choice == "2":
        matrix = read_matrix()
        constant = float(input("Enter constant: "))
        result = multiply_constant(matrix, constant)

    elif choice == "3":
        print("Enter first matrix:")
        a = read_matrix()
        print("Enter second matrix:")
        b = read_matrix()
        result = multiply_matrices(a, b)

    elif choice == "4":
        print("\n1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        transpose_choice = int(input("Your choice: "))
        matrix = read_matrix()
        result = transpose_matrix(matrix, transpose_choice)

    elif choice == "5":
        matrix = read_matrix()
        result = determinant(matrix)

    elif choice == "6":
        matrix = read_matrix()
        result = inverse_matrix(matrix)

        if result is None:
            print("This matrix doesn't have an inverse.")
            continue

    else:
        print("Invalid choice.")
        continue

    if result is None:
        print("The operation cannot be performed.")
    elif isinstance(result, list):
        print("The result is:")
        if result and isinstance(result[0], list):
            print_matrix(result)
        else:
            print(result)
    else:
        print("The result is:")
        print(f"{result:g}")