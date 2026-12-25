


# Logical operators in Python are used to combine conditional statements. 
# They allow you to evaluate multiple conditions and return a boolean value (True or False) based on the logic applied. 
# The three main logical operators in Python are:            


# 1. and: Returns True if both statements are true.
# 2. or: Returns True if one of the statements is true.
# 3. not: Returns True if the statement is false.


age = 25
if age >= 18 and age <= 30:
 print("Eligible")
else:
 print("Not Eligible")


#or : Returns True if one of the statements is true.

if age < 18 or age > 30:
 print("Not Eligible")
else:
 print("Eligible")


 #not : Returns True if the statement is false.
if not(age < 18 or age > 30):
 print("Eligible")
else:
 print("Not Eligible")