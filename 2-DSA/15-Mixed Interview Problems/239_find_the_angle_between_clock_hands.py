# Question 239: Find the angle between clock hands.
# Hint: Compute `hour_angle = (h % 12) * 30 + m * 0.5` and `min_angle = m * 6`; take `min(diff, 360 - diff)`.
# Expected Complexity: Time O(1), Space O(1)
