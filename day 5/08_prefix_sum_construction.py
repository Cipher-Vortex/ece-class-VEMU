# Prefix Sum Construction & Cumulative Sum

arr = list(map(int, input("Enter array elements: ").split()))

prefix = [0] * len(arr)
if arr:
    prefix[0] = arr[0]
    for i in range(1, len(arr)):
        prefix[i] = prefix[i - 1] + arr[i]

print("Original array:", arr)
print("Prefix sum:    ", prefix)
