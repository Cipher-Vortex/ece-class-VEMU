# Matrix Multiplication

r1 = int(input("Enter rows of A: "))
c1 = int(input("Enter cols of A: "))
print("Enter Matrix A:")
A = [list(map(int, input().split())) for _ in range(r1)]

r2 = int(input("Enter rows of B: "))
c2 = int(input("Enter cols of B: "))
print("Enter Matrix B:")
B = [list(map(int, input().split())) for _ in range(r2)]

result = [[0] * c2 for _ in range(r1)]

for i in range(r1):
    for j in range(c2):
        for k in range(c1):
            result[i][j] += A[i][k] * B[k][j]

print("A * B =", result)
