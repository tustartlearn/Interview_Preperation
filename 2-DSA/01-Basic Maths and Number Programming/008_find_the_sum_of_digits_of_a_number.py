# Question 8: Find the sum of digits of a number.
# Hint: Use `abs(n)` and repeatedly add `n % 10` while doing `n //= 10` until `n == 0`.
# Expected Complexity: Time O(log10 n), Space O(1)

num = '7897'
total = 0

for i in num:
    total += int(i)  # Convert each character digit to int before adding

print(total)  # Output: 31

