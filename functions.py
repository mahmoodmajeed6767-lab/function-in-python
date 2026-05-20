# def my_function():
#     print("Hello from a function")
# my_function()

# def my_function():
#     print("Hello from a function")
# my_function()
# my_function()
# my_function()

# tem1 = 77
# celsius1 = (tem1-32)*5/9
# print(celsius1)

# tem2 = 95
# celsius2 = (tem2 -32)*5/9
# print(celsius2)

# tem3 = 50
# celsius3 = (tem3 - 32)*5/9
# print(celsius3)

# def fahrenheit_to_celsius(fahrenheit):
#     return (fahrenheit -32)*5/9
# print(fahrenheit_to_celsius(77))
# print(fahrenheit_to_celsius(95))
# print(fahrenheit_to_celsius(50))


# def get_greeding():
#     return "Hello from a function"
# message = get_greeding()
# print(message)


# def my_function():
#     pass

# def my_function(fname):
#     print(fname +" Refsnes")
# my_function("Email")
# my_function("Tobias")
# my_function("linus")

# def my_function(name):
#     print("hello",name)
# my_function("Awais")


# def my_function(fname,lname):
#     print(fname + " " + lname)
# my_function("awais","siawa")


# def my_function(name = "friend"):
#     print("hello",name)
# my_function("Email")
# my_function("tobias")
# my_function()
# my_function("linus")

# def my_function(animal,name):
#     print("I have a ",animal)
#     print("my",animal + "'s is",name)
# my_function("dog","buddy")

# def my_function(animal,name,age):
#     print("I have a",age,"year old",animal, "named",name)
# my_function(animal="dog",age=5,name="Buddy")

# def new_function(fruits):
#     for fruit in fruits:
#         print(fruit)
# my_fruits = ["apple","banana","cherry"]
# new_function(my_fruits)

# def my_function(person):
#     print("Name",person["name"])
#     print("age",person["age"])
# my_person= {"name":"awais","age":18}
# my_function(my_person)
    
# def new_function(*args):
#     print("type of ",type(args))
#     print("first argument",args[0])
#     print("second argument",args[1])
#     print("Third argument", args[2])
#     print("all the argument",args)
# new_function("name","email","age")


# def new_function(*numbers):
#     total = 0
#     for num in numbers:
#         total += num
#     return total
# print(new_function(1,2,3,4,5))

# def my_function(**myvar):
#     print("Type:", type(myvar))
#     print("Name:",myvar["name"])
#     print("Age",myvar["age"])
#     print("All data:",myvar)
# my_function(name= "tobias",age = 30,city ="bergen")


# def myfunc():
#     x = 300
#     print(x)
# myfunc()

# x= 300
# def student():
#     print(x)
# student()
# print(x)

# def function():
#     global x
#     x = 20
# function()
# print(x)


###################
# def greet():
#     print("Hello from a function")
# greet()

# def my_funcion():
#     print("hello from a function")
# my_funcion()
# my_funcion()

# def fahrenheit_to_celsius(farenheit):
#     return (farenheit - 32) * 5/9
# print(fahrenheit_to_celsius(77))
# print(fahrenheit_to_celsius(95))

# def get_greeting():
#     return "Hello from a function"
# message = get_greeting()
# print(message)

# def my_function():
#     pass


# def my_function(fname):
#     print(fname + " Refsnes")
# my_function("Email")
# my_function("Tobias")
# my_function("Linus")

# def my_function(name):
#     print("hello",name)
# my_function("Awais")

# def my_function(fname,lname):
#     print(fname + " " + lname)
# my_function("Email","Refsnes")

# def my_function(name = "friend"):
#     print("hello",name)
# my_function("Email")
# my_function("Tobias")
# my_function()
# my_function("linus")

# def my_function(animal,name):
#     print("I have a ",animal)
#     print("My",animal + "'s name is ",name)
# my_function(animal="dog",name="Buddy")

# def my_function(animal,name,age):
#     print("I have a",age,"year old",animal,"named",name)
# my_function(animal="dog",name= "buddy",age=5)

# def my_function(fruits):
#     for fruit in fruits:
#         print(fruit)
# my_list = ["apple","banana","cherry"]
# my_function(my_list)

# def my_function(person):
#     print("Name:",person["name"])
#     print("Age:",person["age"])
# my_person ={"name":"awais","age":21}
# my_function(my_person)

# def my_function(*args):
#     print("type:",type(args))
#     print("first argument:",args[0])
#     print("first argument:",args[1])
#     print("all first argument:",args)

################################################
## Python Lambda ## 

# def square_area():
#     return lambda side : side * side
    

# area = square_area()
# print(area(5))

# def power(choice):

#     if choice == 1:
#         return lambda x: x * x

#     elif choice == 2:
#         return lambda x: x * x * x
#     elif choice == 3:
#         return lambda x: x**x
    

# square = power(1)
# cube = power(2)
# power_op = power(3)


# print(square(4))
# print(cube(4))
# print(power_op(3))

