# Question 1: Check whether a number is even or odd.
# Hint: Use the modulo operator (`n % 2 == 0`) or bitwise AND (`(n & 1) == 0`).
# Expected Complexity: Time O(1), Space O(1)


n = int(input("Enter the number check is it odd and even: "))

if(n % 2 == 0):
    print(f"{n} is even")
else:
    print(f"{n} is odd")