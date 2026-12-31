# Question 87: Find the longest substring without repeating characters.
# Hint: Sliding window `[left, right]` with `last_seen[ch]` map; move `left = max(left, last_seen[ch] + 1)` on repeat.
# Expected Complexity: Time O(n), Space O(k)
