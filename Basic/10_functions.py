"""
Defining a Function:
A function is a reusable block of code or programming statements designed to perform a certain task.
To define or declare a function, Python provides the def keyword. The following is the syntax for defining a function.
The function block of code is executed only if the function is called or invoked.
"""
#Declaring and Calling a Function:
# When we make a function, we call it declaring a function.
# When we start using the it, we call it calling or invoking a function. Functions can be declared with or without parameters.

#Function without Parameters: Function can be declared without parameters.

def generate_name():
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    name = first_name + " " + last_name
    print(name)

generate_name()

#Function with Parameters:
# In a function we can pass different data types(number, string, boolean, list, tuple, dictionary or set) as parameters.

#Single Parameter: If our function takes a parameter we should call our function with an argument
def imprimir(x):
    print(x)

imprimir(34)
imprimir('Asier Salvo')
imprimir(True)
imprimir([1,2,3])
imprimir((1,2,3))

#Two Parameter: A function may or may not have a parameter or parameters.
# A function may also have two or more parameters.
# If our function takes parameters we should call it with arguments.
def sumar(x,y):
    print(type(x))
    print(type(y))
    print(x+y)

sumar(4,5)
sumar('5','4')
sumar((4,5),(5,6))
sumar(5.4,8)

#Passing Arguments with Key and Value: If we pass the arguments with key and value, the order of the arguments does not matter.
def nombre_completo(name,surname):
    print(name+' '+surname)

nombre_completo(surname='Salvo',name='Asier') #aquí paso al reves los argumentos, pero como los paso definidos no pasa nada el orden

#Function Returning a Value:
# If we do not return a value with a function, then our function is returning None by default.
# To return a value with a function we use the keyword return followed by the variable we are returning.
# We can return any kind of data types from a function.

def super_nombre(name,surname):
    return name+' '+surname

print(super_nombre('Asier','Salvo'))

#Function with Default Parameters: Sometimes we pass default values to parameters, when we invoke the function.
# If we do not pass arguments when calling the function, their default values will be used.

def greetings (name = 'Peter'):
    message = name + ', welcome to Python for Everyone!'
    return message
print(greetings()) #aquí no metemos nada pero tiene un valor por defecto (Peter)
print(greetings('Asabeneh'))

#Arbitrary Number of Arguments: If we do not know the number of arguments we pass to our function,
# we can create a function which can take arbitrary number of arguments by adding * before the parameter name.

def sumatorio(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(sumatorio(1,2))
print(sumatorio(1,2,4,7,6,23,78))

#Dictionary unpacking: You can call a function which has named arguments using a dictionary with matching key names. You do so using **.
my_dictionary = {'name':'Asier','surname':'Salvo'}
print(super_nombre(**my_dictionary))

#Arbitrary Number of Named Arguments: You can also define a function to accept an arbitrary number of named arguments.
def super_dictionary(**dictionary):
    for n,m in dictionary.items():
        print(n,m)

other_dict = {'name':'Asier','surname':'Salvo','edad':38,'ciudad':'Lugo'}
super_dictionary(**other_dict)

#Function as a Parameter of Another Function
#You can pass functions around as parameters
def square_number (n):
    return n ** n
def do_something(f, x):
    return f(x)
print(do_something(square_number, 3)) # 27