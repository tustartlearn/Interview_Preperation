# Question 201: Find the longest common subsequence.
# Hint: 2D DP: if `s1[i-1] == s2[j-1]` -> `1 + dp[i-1][j-1]`, else `max(dp[i-1][j], dp[i][j-1])`.
# Expected Complexity: Time O(m * n), Space O(m * n)
