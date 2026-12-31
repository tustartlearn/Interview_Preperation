# Question 6: Reverse a number.
# Hint: Extract digits using `n % 10`, build `rev = rev * 10 + digit`, and shrink `n //= 10` (preserve negative sign separately).
# Expected Complexity: Time O(log10 n), Space O(1)


num = 7658
rev = ""

for i in str(num):
    rev +=i

print(int(rev))