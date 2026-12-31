# Question 200: Solve the 0/1 Knapsack problem.
# Hint: For each item, iterate capacity `w` backward from `W` down to `wt[i]`: `dp[w] = max(dp[w], val[i] + dp[w - wt[i]])`.
# Expected Complexity: Time O(N * W), Space O(W)
