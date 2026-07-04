# Addition of two 3x3 matrices

matrix1 = []
matrix2 = []
result = []

print("Enter elements of the first 3x3 matrix:")
for i in range(3):
    row = []
    for j in range(3):
        element = int(input(f"Enter element [{i}][{j}]: "))
        row.append(element)
    matrix1.append(row)

print("\nEnter elements of the second 3x3 matrix:")
for i in range(3):
    row = []
    for j in range(3):
        element = int(input(f"Enter element [{i}][{j}]: "))
        row.append(element)
    matrix2.append(row)

# Add the matrices
for i in range(3):
    row = []
    for j in range(3):
        row.append(matrix1[i][j] + matrix2[i][j])
    result.append(row)

# Display the result
print("\nSum of the two matrices:")
for i in range(3):
    for j in range(3):
        print(result[i][j], end=" ")
    print()