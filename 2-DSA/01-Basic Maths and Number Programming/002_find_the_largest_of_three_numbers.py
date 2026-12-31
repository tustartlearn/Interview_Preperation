# Question 2: Find the largest of three numbers.
# Hint: Compare `a`, `b`, and `c` with `if/elif/else` (or use `max(a, b, c)`).
# Expected Complexity: Time O(1), Space O(1)

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"The largest number is {largest}")




