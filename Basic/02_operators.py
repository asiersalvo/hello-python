# Operadores Aritméticos:
print(3+4)
print(3-4)
print(3/4)
print(3*4)
print(10%2)
print(10//3) #floor division
print(3**4)

# Operadores comparativos:
print('True == True: ', True == True)
print('True == False: ', True == False)
print('False == False:', False == False)

print("aaaa" <= "abaa") #ordenación alfabética por ascii
print(len("aaaa") <= len("abaa"))

""" In addition to the above comparison operator Python uses:

    - is: Returns true if both variables are the same object(x is y)
    - is not: Returns true if both variables are not the same object(x is not y)
    - in: Returns True if the queried list contains a certain item(x in y)
    - not in: Returns True if the queried list doesn't have a certain item(x not in y)
 """

#Operadores lógicos: lógica booleana
# AND; OR; NOT --> tabla de operación lógica AND/OR

print(3 > 4 and 4 > 3)
print(3 < 4 and 4 > 3)
print(3 > 4 or 4 > 3)
print(3 < 4 or 4 > 3)

##Ejercicios del 30-Days-Of-Python:
print("jargon" in "I hope this course is not full of jargon")
print('on' in 'python' and 'on' in 'dragon')
print("""1 1 1 1 1
2 1 2 4 8
3 1 3 9 27
4 1 4 16 64
5 1 5 25 125""")