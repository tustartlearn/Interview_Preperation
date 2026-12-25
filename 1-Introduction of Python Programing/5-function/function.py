#A function is a reusable block of code that performs one task. Write it once, call it many times.

def greet(name):
    return 'hello' +' '+ name

print(greet("Tushar"))



def add(a, b): # a, b are parameters
    print(a + b)
add(10, 20)   



def greet(name="Tushar", greeting="Hello"):
 print(greeting, name)
greet()
greet("Rahul")
greet(greeting="Hi", name="Asha") # keyword arguments, any order
def power(base, exp, /): # positional-only (3.8+)
 return base ** exp
def report(*, title, year): # keyword-only
 print(title, year)
print(power(2, 10))
report(title="Q3", year=2026)