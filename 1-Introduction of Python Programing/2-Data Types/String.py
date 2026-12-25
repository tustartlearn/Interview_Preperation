name = "Tushar"
print(type(name)) 

# String operations
print(len(name))  # Length of the string
print(name.upper())  # Convert to uppercase
print(name.lower())  # Convert to lowercase 

# String indexing 

name = "Python"
print(name[0], name[1], name[2])
print(name[-1], name[-2])
# name[0] = "J" # TypeError: strings are immutable 

# Slicing


name = "Tushar"
print(name[0:3])
print(name[2:5])
print(name[:3], name[3:])
print(name[::2]) # every second character
print(name[::-1]) # reversed 
 




name = "madam"

reverse = ""

for i in name:
    reverse = i + reverse

if name == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")
    
