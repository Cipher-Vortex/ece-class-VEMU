# Matrix Transpose

rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

print("Enter matrix:")
matrix = [list(map(int, input().split())) for _ in range(rows)]

transpose = [[0] * rows for _ in range(cols)]

for i in range(rows):
    for j in range(cols):
        transpose[j][i] = matrix[i][j]

print("Transpose:", transpose)
