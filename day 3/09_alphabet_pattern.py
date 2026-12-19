# Alphabet Pattern

n = int(input("Enter rows N: "))

for i in range(1, n + 1):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()
