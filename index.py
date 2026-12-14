# print("Hello")
# a = input(str("enter a string:"))
# print("Hello",a)
# print(5 & 3 )
# print(5 | 3 )
# print(5 ^ 3 )
# print(~3 )
# print(5 >> 3 )
# print(5 << 3 )

#odd or even 
def is_even_or_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def is_even(n):
    return(n & 3) == 0
print(is_even(5))
print("Even" if is_even(5) else "Odd")


