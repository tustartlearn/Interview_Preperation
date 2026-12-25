a = True

print(type(a))

# Membership operators ('in' and 'not in') return a boolean (True / False)
fruits = ["apple", "banana", "mango"]
print("'banana' in fruits:", "banana" in fruits)       # True
print("'grape' in fruits:", "grape" in fruits)         # False
print("'grape' not in fruits:", "grape" not in fruits) # True

word = "Python"
print("'Py' in word:", "Py" in word)                   # True
print("'py' in word:", "py" in word)                   # False (case-sensitive)

scores = {"Aarav": 90, "Diya": 85}
print("'Aarav' in scores:", "Aarav" in scores)         # True (checks dict keys)
print("90 in scores:", 90 in scores)                   # False (does not check values)


