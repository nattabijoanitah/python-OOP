# exceptions
# how to dohandleerrors
# age = int(input("age :"))
# # print(age)

# try :
#   age = int(input("age"))
#   income = 20000
#   risk = income /age 
#   print(age)
# except ZeroDivisionError :
#   print("value error")
# except ValueError :
#   print("Invalid value")


# comments in python
# we use commens to add notes to our codes
# comments are ignored by python 
#  they are used to communicate with other develpoers , explain our codes 
# comments are good but toomuch of anything is bad.



#  classes in python 
# we use classes to define new types
# numbers ,booleans , strings 
# lists , dictionaries
# creating alist of numbers
# we start by defining a class andd giving it a name
# when naming classses we dont use underscores for multiple words instead we capitalise the first leter of each word.
# class Point :
#   def move (self):
#     print("move")

#     def draw(self):
#       print("draw")

#       point1 = Point()
#       point1.x = 10 
#       point1.y = 20
#       print(point1.x)
#       point1.draw()

#       point2 = Point()
#       point2.x = 9
#       print(point2.x)



# constructors
# aconstructor is a fnction that gets the type of created object.
# class Point :
#   def __init__(self ,x , y ):
#     self.x = x
#     self.y = y
#     pass 
#   def move (self) :
#     print("move")


#   def draw(self) :
#       print("draw")


# point = Point(10 , 20 )
# point.x= 11
# print(point.x)
# exercise def a new type called person andthisperson has a name and talk
# class Person :
#    def __init__(self , name ):
#        self.name =name
#        pass
#    def talk(self):
#         print(f"hi ,l am  {self.name}")

# john = Person("nattly goshen")
# john.talk()

# zadan = Person("zadan goshens")
# zadan.talk()




# inheritance
# is a mechanism of reusing code .
# python doesnot want an empty class
# class Mammal:
#   def walk(self):
#     print("walk")

# class Dog(Mammal):
#     def bark(self):
#        print("bark")



#     class Cat(Mammal) :
#        def be_annoying(self):
#           print("annoying")


# dog1 = Dog()
# dog1.walk()
# cat1 = Cat()
# cat1.annoying()



# modulesin python 
# is basically afile with python codes
# like sections in supermarkets .


