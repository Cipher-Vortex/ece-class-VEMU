# Left and Right Sum Arrays (And Absolute Difference)

arr = list(map(int, input("Enter array elements: ").split()))
n = len(arr)

left_sum = [0] * n
right_sum = [0] * n

for i in range(1, n):
    left_sum[i] = left_sum[i - 1] + arr[i - 1]

for i in range(n - 2, -1, -1):
    right_sum[i] = right_sum[i + 1] + arr[i + 1]

diff = [abs(left_sum[i] - right_sum[i]) for i in range(n)]

print("Left sums: ", left_sum)
print("Right sums:", right_sum)
print("Abs diff:  ", diff)
