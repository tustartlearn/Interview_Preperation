# Question 138: Count subarrays whose sum equals K.
# Hint: Keep `prefix_counts = {0: 1}`; at each step add `prefix_counts.get(curr_sum - k, 0)` and update map.
# Expected Complexity: Time O(n), Space O(n)
