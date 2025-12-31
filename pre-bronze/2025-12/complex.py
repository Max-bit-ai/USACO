import random

rows, cols = map(int, input("Enter rows and columns (e.g., 3 4): ").split())


matrix = [[random.randint(-10, 10) for _ in range(cols)] for _ in range(rows)]

# Print the matrix
for row in matrix:
    print(row)
