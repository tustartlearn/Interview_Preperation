# Question 91: Find the minimum characters to add to make a string palindrome.
# Hint: Compute the KMP LPS array of `s + '#' + s[::-1]`; answer is `len(s) - lps[-1]`.
# Expected Complexity: Time O(n), Space O(n)
