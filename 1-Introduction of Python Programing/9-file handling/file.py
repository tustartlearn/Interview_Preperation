# File Handling Practice: Reading a file using open() and read()
f = open(r"1-Introduction of Python Programing\9-file handling\demo.txt", "r")

data = f.read()
print(data)

print(type(data))
f.close()
