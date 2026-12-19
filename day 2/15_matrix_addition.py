rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

print("Enter Matrix A:")
A = [list(map(int, input().split())) for _ in range(rows)]

print("Enter Matrix B:")
B = [list(map(int, input().split())) for _ in range(rows)]

result = [[0] * cols for _ in range(rows)]

for i in range(rows):
    for j in range(cols):
        result[i][j] = A[i][j] + B[i][j]

print("A + B =", result)
