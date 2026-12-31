# Question 7: Check whether a number is a palindrome.
# Hint: Compare the number with its reverse (`% 10` / `// 10` or string reversal).
# Expected Complexity: Time O(log10 n), Space O(1)

num = int(input("Enter the Number: "))
rev = ''

for i in str(abs(num)):
    rev = i + rev  # Prepend digit so `rev` is actually reversed

if num >= 0 and num == int(rev):
    print("Palindrome")
else:
    print("Not palindrome")


# Single-number check without reversing a string (Two Pointers):
# s = '121'
# left, right = 0, len(s) - 1
# ok = True
# while left < right:
#     if s[left] != s[right]:
#         ok = False
#         break
#     left += 1
#     right -= 1
# print('palli' if ok else 'not palli')



        
          