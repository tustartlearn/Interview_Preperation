# Question 4: Find the factorial of a number using a loop.
# Hint: Initialize `ans = 1` and multiply `ans *= i` for `i` from `1` to `n` (note `0! = 1`).
# Expected Complexity: Time O(n), Space O(1)

def factorial(n):
    ans = 1                # Initialize once BEFORE the loop
    for i in range(1, n + 1):
        ans *= i
    return ans             # Return AFTER the loop finishes

print(factorial(4))        # Output: 720