# Question 208: Solve the coin change combinations problem.
# Hint: Put `coin` in the OUTER loop and `amt` in the INNER loop (`dp[amt] += dp[amt - coin]`) so order doesn't double-count.
# Expected Complexity: Time O(amount * coins), Space O(amount)
