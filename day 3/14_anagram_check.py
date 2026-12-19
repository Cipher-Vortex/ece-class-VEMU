# Anagram Checking

# s1 = input("Enter first string: ") # VEMU
# s2 = input("Enter second string: ") # NEMU
s1 = "VEMU"
s2 = "EMUV"
print(sorted(s1))
print(sorted(s2))
if sorted(s1) == sorted(s2):
    print("Anagrams")
else:
    print("Not Anagrams")
