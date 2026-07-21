## Conditionals ##
"""
By default, statements in Python script are executed sequentially from top to bottom. If the processing logic require so,
the sequential flow of execution can be altered in two way:
· Conditional execution: a block of one or more statements will be executed if a certain expression is true
· Repetitive execution: a block of one or more statements will be repetitively executed as long as a certain expression is true.
In this section, we will cover if, else, elif statements. The comparison and logical operators we learned in previous sections will be useful here.
"""
a = 3
if a>=3:
    print(a)

b=7
if a>=3 and b>=7:
    print(a+b)

if a==3:
    print(b)
elif b==7:
    print(a)
else:
    print(a+b)

#Short Hand: code if condition else code
print(a) if a>3 else print(b)

#If Condition and Logical Operators
if a>3 and b>7:
    print(a+b)
else:
    print(b-a)
#If and Or Logical Operators
if a>3 or b>=7:
    print(a+b)
else:
    print(b-a)

my_string = "Hola"
if my_string:
    print("Kaixo")

if my_string == "Holaa":
    print("Kaixo")
else:
    print("Agur")

#Podemos usar NOT para negar una expresión:
if not my_string:
    print('Kaixo')
else:
    print('Agur') #entra en agur porque my_string no está vacío