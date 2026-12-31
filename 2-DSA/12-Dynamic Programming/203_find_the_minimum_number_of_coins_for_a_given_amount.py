# Question 203: Find the minimum number of coins for a given amount.
# Hint: Initialize `dp = [inf] * (amount + 1)` with `dp[0] = 0`; update `dp[a] = min(dp[a], 1 + dp[a - coin])`.
# Expected Complexity: Time O(amount * coins), Space O(amount)
