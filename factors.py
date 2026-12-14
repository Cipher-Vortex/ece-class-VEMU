n = int(input("Enter a number: "))
factors = []
for i in range(1, n + 1):
    if n % i == 0:
        factors.append(i)

print("Factors of", n, ":", factors)
print("First 5 multiples:", [n * i for i in range(1, 6)])