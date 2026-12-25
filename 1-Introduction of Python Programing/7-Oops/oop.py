#Object-Oriented Programming (OOP) in Python is a programming paradigm that uses "objects" to represent data and methods to manipulate that data. It allows for the creation of classes, which are blueprints for creating objects. OOP helps in organizing code, making it reusable, and improving maintainability.

# A class is a blueprint for creating objects, while an object is an instance of a class. Classes can have attributes (data) and methods (functions) that define the behavior of the objects created from them.

#A constructor is a special method in a class that is automatically called when an object of that class is created. In Python, the constructor method is defined using the `__init__` method. It is used to initialize the attributes of the object. 

#In Python, the `self` parameter is a reference to the current instance of the class. It is used to access variables and methods associated with the current object. When you define methods in a class, you must include `self` as the first parameter of each method. This allows you to refer to instance attributes and other methods within the class.


class Student:
    # name =  "Tushar"
    # color = "blue"

    def __init__(self,fullname):
        self.name = fullname 
        print("Hello i am learning oops")



s1 = Student("Aryan")
# print(s1.color)  

print(s1.name) 


#Attributes are variables that belong to an object or class. They are used to store data associated with the object. In Python, attributes can be defined within the class and can be accessed using the dot notation. 

# Two types of attributes in Python are instance attributes and class attributes. 

# (i) Instance attributes are specific to each object and are defined within the constructor using `self`. 
# (ii)Class attributes are shared among all instances of the class and are defined directly within the class.


#Methods are function that belong to objects

class Student:
    # class attribute
    school_name = "ABC School"

    def add(a, b):
        return a + b 
    
    def __init__(self, fullname, age):
        # instance attributes
        self.name = fullname
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."

print(Student.school_name)  # Accessing class attribute 


# Static methods are methods that belong to the class rather than an instance of the class. 
# They do not require an instance to be called and do not have access to instance attributes or methods. 
# Static methods are defined using the `@staticmethod` decorator. 


class MathOperations:
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

print(MathOperations.add(10, 5))  # Output: 15
print(MathOperations.subtract(10, 5))  # Output: 5  



