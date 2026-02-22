# # # # # string methods is a series of characters
# # # # name = input("enter your name")
# # # # # result = len(name)
# # # # result = name.find("n")
# # # # result = name.rfind("y")
# # # # name = name.capitalise()
# # # # name = name.upper()
# # # # name = name.lower()
# # # result = name.isdigit()
# # # result = name.isalpha()
# # # result = name.isdigit()
# # # # print (result)
# # result = phone_number.count("-")
# # phone_number = phone_number.replace("-","")
# # print(result)
# # validate user input exercise
# username is no more than 12 characters
# username must not contain spaces
# username must not contain digits
# username = input("enter username:")
# username.find("")
# if len(username) > 12:
#     print("the usesrnamecant be morethan 12 characters")
# else:
#     print("welcome {username}")




# format specifiers
# {value:flags} format a value based on what flags are iserted
# .(number)f = round to that many decimal places(fixed point)
# :(number)+ docate that many spaces
# :03 = allocate and zero pad that many spaces
# :<= left justify
# :+= = use a plus sign to indicate a positive value
# :== place a sign to leftmost position
# := insert a space before positive numbers
# :,=comma separators
# example
# price1 = 3.1413354
# price2 =-986.8739
# price3 = 12.53468922
# print(f"price1 is ${price1:.2f}")
# print(f"price2 is $ {price2:.3f}")
# print(f"price1 is $ {price1:10}")
# print(f"price2 is $ {price2:010}")
# print(f"price3 is $ {price3<10,:>10}")







# while loops
# they execute some code WHILE some condition remains True
# name = input("enter your name")
# if name == :
# print("you didnot enter your name")
# else:
# print(f"hello {name}")

# 1 name = input("enter your name:")
# while name =="":
#     print("you didnot enter your name")
#     name = input("enter your name:")
#     print(f"hello {name}")
2 
age=(input("enter your age:"))
while age < 0 :
    print("age cannot be negative")
    age = int(input("enter your age:"))
    print(f"you are {age} years old")
3
food = input("enter a food you like (q to quit):")
while not food =="q":
    print(f"you like {food}")
    food = input("enter another food you like (q to)")

