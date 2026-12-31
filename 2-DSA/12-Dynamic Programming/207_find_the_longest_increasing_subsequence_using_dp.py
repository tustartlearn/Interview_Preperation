# Question 207: Find the longest increasing subsequence using DP.
# Hint: Initialize `dp = [1] * n`; for `j < i` with `nums[j] < nums[i]`, set `dp[i] = max(dp[i], dp[j] + 1)`.
# Expected Complexity: Time O(n^2), Space O(n)
