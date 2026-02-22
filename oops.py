# whats a class?
#  a class is a blueprint.
# class Student:
#   pass
# whats an object ?
# an object is an instance of a class
# s1 = Student(),s1 is an object
# you can create many objects from class:
# s1 =Student()
# s2 = Student() and each object is idependent.


# attributes (variables inside a class)
# aributes store dataand we define them using _init_.
# whats _init_?
# _init_ is a constructor and it runs automatically when you create an object.
# example 
# class Student:
#   def __init__(self , name , age):
#     self.name = name 
#     self.age = age 
    # now we create an object .
# s1 = Student("nattly" , 21)
# print(s1.name)    #nattly
# print(s1.age)    #21
# self refers to the current object
# self.name means "thisobject name"


# methods (functions inside a class )
# methods are behaviours 
# class Student :
#   def __init__(self ,name ,favorite_color):
#     self.name = name 
#     self.favorite_color = favorite_color
  

#   def greet(self):
#     print("Hello ,my name is " , self.name)
# s1 = Student("nattly " , 21)
# s1.greet()


# the pillars of OOP
# encapsulation
# abstraction
# inheritance 
# polymorphism

# encapsulation
# this means hiding internal details 
# we make variables "private" using double underscore
# class BankAccount :
#   def __init__(self , balance):
#     self.balance = balance 

# acc = BankAccount(2000)
# print(acc._balance)    #this gives error because _balance is private 

# class BankAccount:
#   def __init__(self , balance):
#       self.__balance = balance 
  
#   def get_balance(self):
#      return self.__balance
# acc = BankAccount(2000)
# print(acc.get_balance())


# inheritance
# inheritance =one class inherits from another
# example 
# class Person :
#   def __init__(self , name):
#     self.name =name 
#   def speak(self):
#       print("l am speaking")

# class Student(Person):
#   def study(self):
#     print("l am studying")


# s1 = Student("nattly")
# s1.speak()
# s1.study()


# polymorphism 
# /same method different behaviour
# class Dog:
#   def sound(self):
#     print("Bark")

# class Cat:
#   def sound(self):
#     print("Meow")


# animals =[Dog() , Cat()]
# for animal in animals :
#   animal.sound()


# abstraction
# ishiding implementation  details 
# /in python we abstract classes
# from abc import ABC , abstractmethod

# class Shape (ABC):
#   @abstractmethod
#   def area(self):
#     pass

# class Circle(Shape):
#   def __init__(self ,radius):
#     self.radius = radius

#   def area(self ):
#     return 3.14 * self.radius * self.radius
  
# # s = Shape()   # error
# c = Circle(6)
# print(c.area())
    

# class vs instance variables 
# class Student :
#   def __init__(self, name):
#     self.name = name 

# class Student:
#   school = "womens institute in innovation and technology"

#   def __init__(self ,name):
#     self.name = name 

# s1 = Student("nattly")

# print(s1.school)

# _str_ method

# /controls how object prints

# class Student:
#   def __init__(self , name ):
#     self.name = name 
#   def __str__(self):
#     return f"Student name is {self.name }"

# s1 = Student("Nattly")
# print(s1)

# static methods 

# they dont use self and no object is needed
# class Math :
#   @staticmethod
#   def add(m , n ):
#     return m + n 
  
# print(Math.add(7,9))


# /class methods 
# they use cls 

# class Student :
#   school = "witi"

#   @classmethod
#   def change_school(cls , new_name ):
#     cls.school = new_name


# a classis a blue print
# object is a real instance created from a class 
# atribute is a variable stored inside an object 
# method is a function inside a class 
# self is a specific object calling the method 
# init is a constructor that runs automatically when an object is created

