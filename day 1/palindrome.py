n = int(input("Enter a number: "))
print("Palindrome" if int(n) == int(n)[::-1] else "Not Palindrome")


