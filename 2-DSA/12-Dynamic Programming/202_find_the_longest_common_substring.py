# Question 202: Find the longest common substring.
# Hint: 2D DP: if `s1[i-1] == s2[j-1]` -> `1 + dp[i-1][j-1]` (track max), else reset `dp[i][j] = 0`.
# Expected Complexity: Time O(m * n), Space O(m * n)
