# Question 210: Find the minimum path sum in a grid.
# Hint: Accumulate first row and first column, then set `dp[r][c] = grid[r][c] + min(dp[r - 1][c], dp[r][c - 1])`.
# Expected Complexity: Time O(M * N), Space O(N)
