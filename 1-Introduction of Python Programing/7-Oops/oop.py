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
# (ii) Class attributes are shared among all instances of the class and are defined directly within the class.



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








# Four pillar of oops are:-
# 1. Abstraction
# 2. Encapsulation
# 3. Inheritance
# 4. Polymorphism


# ==========================================
# 1. Abstraction
# ==========================================
# Definition: Abstraction means hiding complex implementation details and showing only
# the essential features of an object. In Python, it is achieved using abstract base
# classes (`ABC`) and `@abstractmethod` from the `abc` module.

from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rect = Rectangle(10, 5)
print("Rectangle Area:", rect.area())            # Output: 50
print("Rectangle Perimeter:", rect.perimeter())  # Output: 30

# Example 2

class maths():
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def multiple(self):
        return self.a * self.b
    def add(self):
        return self.a + self.b

m1 = maths( 7,8)

print("Sum of the :", m1.add() )


# ==========================================
# 2. Encapsulation
# ==========================================
# Definition: Encapsulation is the bundling of data (attributes) and methods that operate
# on that data within a single unit (class), and restricting direct access to internal
# data using access modifiers (e.g., private attributes with `__`) to protect it from
# accidental modification.

class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. Remaining balance: {self.__balance}")
        else:
            print("Invalid withdrawal amount or insufficient funds.")

    def get_balance(self):
        return self.__balance


account = BankAccount("Tushar", 1000)
account.deposit(500)                 # Deposited 500. New balance: 1500
account.withdraw(300)                # Withdrew 300. Remaining balance: 1200
print("Balance:", account.get_balance())  # Balance: 1200

# Example 2 

class Account:
    def __init__(self,bal,acc):
        self.balance =  bal
        self.account_no = acc

    def debit(self , amount):
        self.balance -= amount
        print("Rs ", amount, "was debited") 
        print("Total balance = ",self.get_balance())

    def credit(self , amount):
        self.balance += amount
        print("Rs ", amount, 'was debited ')  
        print("Total balance = ",self.get_balance()) 

    def get_balance(self):
        return self.balance


acc1 = Account(120000,7348425385) 

acc1.debit(10000)
acc1.credit(23456) 

# ===========================================================================

# del keyword is used to delete object properties or object itself 
'''
class Student:
    def __init__(self,name):
        self.name = name 

#s1 = Student("Tushar")

print(s1.name)
del s1 
print(s1)

'''

# ==========================================
# Private Attributes & Private Methods
# ==========================================
# Definition: Private methods (and attributes) in Python are prefixed with double
# underscores (`__`). They are meant to be used only inside the class itself and
# cannot be accessed directly from outside the class using `obj.__method()`.
# (Python performs name mangling internally: `_ClassName__method`.)

class Person:
    def __init__(self, name):
        self.__name = name  # Private attribute

    def __hello(self):      # Private method
        print(f"Hello, {self.__name}! (called from private method)")

    def welcome(self):      # Public method calling the private method
        self.__hello()


p1 = Person("Tushar")
p1.welcome()       # Works: Hello, Tushar! (called from private method)
# p1.__hello()     # Raises AttributeError: 'Person' object has no attribute '__hello'




    

# ==========================================
# 3. Inheritance
# ==========================================
# Definition: Inheritance allows a child (derived) class to acquire the attributes and
# methods of a parent (base) class, promoting code reuse and a natural hierarchy.

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call parent constructor
        self.breed = breed

    def bark(self):
        print(f"{self.name} ({self.breed}) says: Woof!")


dog = Dog("Bruno", "Labrador")
dog.eat()   # Inherited from Animal -> Bruno is eating.
dog.bark()  # Defined in Dog -> Bruno (Labrador) says: Woof!

# Type of Inheritance

# Single Inheritance , Multilevel Inheritance ,Multilevel Inheritance 

#Super method is used to accept the property from the parent

# ==========================================
# 4. Polymorphism
# ==========================================
# Definition: Polymorphism means "many forms" — the same method name or interface can
# behave differently depending on the object calling it (e.g., method overriding).

class Bird:
    def speak(self):
        return "Some bird sound"


class Sparrow(Bird):
    def speak(self):
        return "Chirp chirp!"


class Crow(Bird):
    def speak(self):
        return "Caw caw!"


def make_bird_speak(bird):
    print(bird.speak())


for b in [Sparrow(), Crow()]:
    make_bird_speak(b)
# Output:
# Chirp chirp!
# Caw caw!


