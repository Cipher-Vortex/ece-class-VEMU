rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

print("Enter matrix rows:")
matrix = [list(map(int, input().split())) for _ in range(rows)]

print("Matrix:")
for row in matrix:
    for val in row:
        print(val, end=" ")
    print()
