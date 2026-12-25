i = 1
while i <= 5:
 print(i)
 i = i + 1

# break statement
for i in range(1, 10):
    if i == 5:
        break  # Leave the loop completely

    print(i, end=" ")

print()

# continue statement
for i in range(1, 6):
    if i == 3:
        continue  # Skip this iteration only

    print(i, end=" ")