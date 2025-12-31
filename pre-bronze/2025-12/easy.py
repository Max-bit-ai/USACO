import random

rows = int(input("How many rows ? "))
cols = int(input("How many columns? "))


matrix = []
for i in range(rows):
    row = []
    for j in range(cols):
    
        row.append(random.randint(-10, 10))
    matrix.append(row)


for row in matrix:
    print(row)
