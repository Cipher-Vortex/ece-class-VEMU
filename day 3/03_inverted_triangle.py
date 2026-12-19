# Inverted Triangle Pattern

n = int(input("Enter rows N: "))

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
