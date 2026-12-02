# Matrix addition, transpose, row sums, and column sums.

A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8, 9], [10, 11, 12]]


def validate_matrix(matrix, name):
    if not matrix:
        raise ValueError(f"{name} must not be empty.")
    width = len(matrix[0])
    if width == 0 or any(len(row) != width for row in matrix):
        raise ValueError(f"{name} must be rectangular.")


validate_matrix(A, "Matrix A")
validate_matrix(B, "Matrix B")

if len(A) != len(B) or len(A[0]) != len(B[0]):
    raise ValueError("Matrix addition requires equal dimensions.")

addition = [
    [A[row][col] + B[row][col] for col in range(len(A[0]))]
    for row in range(len(A))
]
transpose = [list(column) for column in zip(*A)]
row_sums = [sum(row) for row in A]
column_sums = [sum(A[row][col] for row in range(len(A))) for col in range(len(A[0]))]

print("Addition:")
for row in addition:
    print(row)

print("\nTranspose of A:")
for row in transpose:
    print(row)

print("Row Sums:", row_sums)
print("Column Sums:", column_sums)
