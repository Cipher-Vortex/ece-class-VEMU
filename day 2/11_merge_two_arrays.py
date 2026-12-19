# Merging Two Arrays

a = list(map(int, input("Enter first array: ").split()))
b = list(map(int, input("Enter second array: ").split()))

merged = a + b
merged.sort()

print("Merged Sorted Array:", merged)
