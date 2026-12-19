# Sorting-Based Problem: Kth Smallest & Kth Largest Element

arr = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter K: "))

arr.sort()

print("Kth Smallest:", arr[k - 1])
print("Kth Largest:", arr[-k])
