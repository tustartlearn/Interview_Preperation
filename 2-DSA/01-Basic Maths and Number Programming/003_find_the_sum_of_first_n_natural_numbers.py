# Question 3: Find the sum of first N natural numbers.
# Hint: Use the arithmetic series formula `n * (n + 1) // 2` instead of looping.
# Expected Complexity: Time O(1), Space O(1)


n = int(input("Enter the value of n: "))

# if n < 1:
#     print("Please enter a positive integer (n >= 1).")
# else:
total = n * (n + 1) // 2
print(f"Sum of first {n} natural numbers is {total}")
