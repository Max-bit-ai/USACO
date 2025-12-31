n, m = map(int, input().split())

matrix1 = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix1.append(row)

matrix2 = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix2.append(row)

result = []
for i in range(n):
    new_row = []
    for j in range(m):
        new_row.append(matrix1[i][j] + matrix2[i][j])
    result.append(new_row)


for row in result:
    print(*row)
