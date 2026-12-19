arr = list(map(int, input("Enter array elements: ").split()))
n = len(arr)

print(f"All {n * (n + 1) // 2} subarrays:")
for start in range(n):
    for end in range(start, n):
        print(arr[start:end + 1])
