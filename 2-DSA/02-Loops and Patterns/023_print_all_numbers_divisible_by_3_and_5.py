# Question 23: Print all numbers divisible by 3 and 5.
# Hint: Loop through the range and check `i % 3 == 0 and i % 5 == 0` (equivalent to `i % 15 == 0`).
# Expected Complexity: Time O(n), Space O(1)

for i in range(1,100+1):
    if i % 3 == 0 and i % 5 == 0:
        print(i) 

