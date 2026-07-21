# Strings:
my_string = "Hola señor"
my_other_string = 'Hola, otro señor'
print(my_string)
print(my_other_string)
print(len(my_string))
print(len(my_other_string))
print(my_string + my_other_string)
multiline_string = """I am a teacher and enjoy teaching.
I didn't find anything as rewarding as empowering people.
That is why I created 30 days of python."""
print(multiline_string)
first_name = 'Asier'
last_name = 'Salvo'
space = ' '
full_name = first_name  +  space + last_name
print(full_name)

#escape sequences:
"""\n: new line
\t: Tab means(8 spaces)
\\: Back slash
\': Single quote (')
\": Double quote (")"""
print("Hola\nAsier\t¿Qué tal? \\ Hola Mark O\'Hara")

# String formatting:
"""
%s - String (or any object with a string representation, like numbers)
%d - Integers
%f - Floating point numbers
"%.number of digitsf" - Floating point numbers with fixed precision"""

name, surname, age = "Asier","Salvo",38
print("Mi nombre es %s %s y mi edad es %d" %(name,surname,age)) #manera vieja, sin format
print("Mi nombre es {} {} y mi edad es {}".format(name,surname,age)) #manera nueva con format

#String Interpolation / f-Strings
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

#Desempaquetado de carácteres:
language = "Python"
a,b,c,d,e,f = language
print(a)
print(b)

# Negative index:
print(language[0])
print(language[1])
print(language[-1])
print(language[-2])

# Slicing python strings:
print(language[0:3])
print(language[:-1])
print(language[:])
print(language[-1:])

# Reversing a string:
print(language[::-1])

# Skipping Characters:
print(language[0:-1:2]) #de inicio a fin, saltando cada 2 --> Pto
print(language[0:-1:3]) #de inicio a fin, saltando cada 3 --> Ph

#### String Methods ####
#len --> cantidad de carácteres
#capitalize()
idioma = "castellano"
print(idioma.capitalize())
#count() --> contar carácteres
print(idioma.count("a"))
#upper
print(idioma.upper())
#endswith() Checks if a string ends with a specified ending
print(idioma.endswith("ano"))
#expandtabs()
tabs = "30\tdías\tde\tPython"
print(tabs) #--> por defecto \t es 8 espacios en blanco, expandtabs sirve para aumentar este valor
print(tabs.expandtabs(20))
#find() Returns the index of the first occurrence of a substring, if not found returns -1
print(tabs.find("d"))
#rfind() Returns the index of the last occurrence of a substring, if not found returns -1
print(tabs.rfind("d"))
#format(): formats string into a nicer output [visto más arriba]
#index(): Returns the lowest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1). If the substring is not found it raises a valueError
print(tabs.index("d",4))
#rindex(): Returns the highest index of a substring, additional arguments indicate starting and ending index (default 0 and string length - 1)
#isalnum(): Checks alphanumeric character
print(tabs.isalnum()) #--> los espacios o tabulaciones no son alphanumeric
#isalpha(): Checks if all string elements are alphabet characters (a-z and A-Z)
print(tabs.isalpha())
#isdecimal(): Checks if all characters in a string are decimal (0-9)
print("134".isdecimal())
#isdigit(): Checks if all characters in a string are numbers (0-9 and some other unicode characters for numbers)
print("456A".isdecimal())
#isnumeric(): Checks if all characters in a string are numbers or number related (just like isdigit(), just accepts more symbols, like ½)
print("990".isnumeric())
#isidentifier(): Checks for a valid identifier - it checks if a string is a valid variable name
print(tabs.isidentifier())
print("nombre_variable".isidentifier())
#islower(): Checks if all alphabet characters in the string are lowercase
print("lower".islower())
print("loweR".islower())
#isupper(): Checks if all alphabet characters in the string are uppercase
print("UPPER".isupper())
print("upper".isupper())
#join(): Returns a concatenated string
lista_uno = ["Asier","Salvo",str(38)]
print(" ".join(lista_uno))
#strip(): Removes all given characters starting from the beginning and end of the string
print(" ".join(lista_uno).strip('A8'))
#replace(): Replaces substring with a given string
print(" ".join(lista_uno).replace("Salvo","Borda"))
#split(): Splits the string, using given string or space as a separator
print(", ".join(lista_uno).split(","))
print(", ".join(lista_uno).split(", "))
#title(): Returns a title cased string
print("hola que tal".title())
#swapcase(): Converts all uppercase characters to lowercase and all lowercase characters to uppercase characters
print("Hola Que Tal".swapcase())
#startswith(): Checks if String Starts with the Specified String
print("Hola, qué tal?".startswith("Hola"))