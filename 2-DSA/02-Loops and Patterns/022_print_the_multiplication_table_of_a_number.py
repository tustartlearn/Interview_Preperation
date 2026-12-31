# Question 22: Print the multiplication table of a number.
# Hint: Loop `i` from `1` to `10` and print `n * i` on each line.
# Expected Complexity: Time O(1), Space O(1)
n = int(input("Enter a number: "))
i = 1

while i <= 10:
    print(f"{n} x {i} = {n * i}")
    i += 1

