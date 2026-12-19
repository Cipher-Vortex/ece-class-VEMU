# Introduction to Subarrays: Subarray vs Subsequence

arr = [10, 20, 30, 40]
n = len(arr)

print("Array:", arr)
print("Total subarrays (n*(n+1)//2):", n * (n + 1) // 2)
print

("Total subsequences (2^n):     ", 2 ** n)

# Subarray: MUST be contiguous (adjacent elements)
print("\nExample Subarray [20, 30]:", arr[1:3])

# Subsequence: keeps relative order, can skip elements
subseq = [arr[0], arr[2], arr[3]]  # [10, 30, 40]
print("Example Subsequence [10, 30, 40]:", subseq)


# LeetCode 392: Is Subsequence (Two Pointers)
def is_subsequence(s: str, t: str) -> bool:
    i = 0  # Pointer for s
    j = 0  # Pointer for t

    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1

    return i == len(s)


s = input("\nEnter subsequzence s (e.g. abc): ")
t = input("Enter main string t (e.g. ahbgdc): ")
print("Is s a subsequence of t?", is_subsequence(s, t))
