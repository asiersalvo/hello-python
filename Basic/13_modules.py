## Modules ##
#A module is a file containing a set of codes or a set of functions which can be included to an application.
# A module could be a file containing a single variable, a function or a big code base.

#Creating a Module
# To create a module we write our codes in a python script and we save it as a .py file.
# Create a file named mymodule.py inside your project folder.

#Importing a Module
# To import the file we use the import keyword and the name of the file only.
from module import sum,resta
print(sum(1,2,3))

#Import Functions from a Module
# We can have many functions in a file and we can import all the functions differently.
print(resta(45,43,45)) #cuando importamos una operación concreta de un módulo no tenemos que referenciar el módulo

#Import Functions from a Module and Renaming:
# During importing we can rename the name of the module.
from module import multiplicar as mult
print(mult(1,2,3))

############################

#Import Built-in Modules:
# Like other programming languages we can also import modules by importing the file/function using the key word import.
# Let's import the common module we will use most of the time.
# Some of the common built-in modules: math, datetime, os,sys, random, statistics, collections, json,re
import math
print(math.pi)

#OS Module:
# Using python os module it is possible to automatically perform many operating system tasks.
# The OS module in Python provides functions for creating, changing current working directory, and removing a directory (folder),
# fetching its contents, changing and identifying the current directory.


