def fib_simple(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

n = int(input("Enter N: "))
print("Nth Fibonacci:", fib_simple(n))