## LOOPS ##
"""
Life is full of routines. In programming we also do lots of repetitive tasks.
In order to handle repetitive task programming languages use loops. Python programming language also provides the following types of two loops:
· while loop
· for loop
"""
#WHILE: We use the reserved word while to make a while loop.
# It is used to execute a block of statements repeatedly until a given condition is satisfied.
# When the condition becomes false, the lines of code after the loop will be continued to be executed.
a = 0
while a < 10:
    print('Valor de a: ',a)
    a+=1 #importante hacer cambiar la condición para que el bucle no sea infinito

#If we are interested to run block of code once the condition is no longer true, we can use else.
while a < 10:
    print('Valor de a: ',a)
    a+=1
else:
    print('El valor de a fuera del while: ',a)

#Break and Continue - Part 1:
# Break: We use break when we like to get out of or stop the loop.
b=0
while b<10:
    print('Valor de b: ',b)
    b+=1
    if b==5:
        #break
        print('Aquí va un break')

print("\n")
# Continue: With the continue statement we can skip the current iteration, and continue with the next:
b=0
while b<10:
    if b==5:
        b+=1
        continue
    else:
        print('Valor de B: ',b)

    b+=1
else:
    print('Valor else del while: ',b)

print('Valor fuera del while: ',b)

#FOR: A for keyword is used to make a for loop, similar with other programming languages, but with some syntax differences.
# Loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).
language = "Python"
for n in language:
    print(n)
print("\n")
for i in range(len(language)):
    print(language[i])
#for in a list:
lista = ['a','b','c','d']
for n in lista:
    print(n)
#for in a tuple:
number = (1,2,3,4,5,6,7,8,9,10)
for n in number:
    print(n)
#for in a dictionary:
diccionario = {"Nombre":"Asier", "Apellido":"Salvo"}
for n in diccionario:
    print(n) #va a iterar las claves

for n in diccionario.values():
    print(n) #para los valores

for n,m in diccionario.items():
    print(n,m) #para los pares clave-valor

#for in a set:
my_set = {1,2,3,4,5,6,7,8,9,10}
for n in my_set:
    print(n)

#The Range Function: The range() function is used to return a list of numbers.
#The range(start, end, step) takes three parameters: starting, ending and increment.
#By default it starts from 0 and the increment is 1. The range sequence needs at least 1 argument (end).
my_range = range(10)
for n in range(10):
    print(n)
else:
    print("He terminado el for")

for n in range (2,15,2):
    print(n)

#Nested For Loop: We can write loops inside a loop. --> meter un for dentro de otro for

#BREAK + CONTINUE:
#Break: We use break when we want to stop our loop before it is completed.
#Continue: We use continue when we want to skip some of the steps in the iteration of the loop.

for n in range (2,15,2):
    if n==8:
        break # después del 8 ya no pasará nada
    else:
        print(n)

for n in range (2,15,2):
    if n==8:
        continue # el 8 no se llega a pintar, el resto sí porque continua el for
    else:
        print(n)

#For Else: If we want to execute some message when the loop ends, we use else.

#Pass: In python when statement is required (after semicolon), but we don't like to execute any code there,
#we can write the word pass to avoid errors. Also we can use it as a placeholder, for future statements.
for number in range(6):
    pass

