## LISTAS ##
"""
There are four collection data types in Python :

    · List: is a collection which is ordered and changeable(modifiable). Allows duplicate members.
    · Tuple: is a collection which is ordered and unchangeable or unmodifiable(immutable). Allows duplicate members.
    · Set: is a collection which is unordered, un-indexed and unmodifiable, but we can add new items to the set. Duplicate members are not allowed.
    · Dictionary: is a collection which is unordered, changeable(modifiable) and indexed. No duplicate members.

A list is collection of different data types which is ordered and modifiable(mutable). A list can be empty or it may have different data type items.
"""
my_list = list()
my_other_list = []
print(my_list)
print(len(my_list))
print(my_other_list)

fruits = ['banana', 'orange', 'mango', 'lemon']
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']
print("La cantidad de frutas: "+str(len(fruits)),"/ la lista:",fruits)
print(type(my_list))

#Index:
print("Elemento 1 de la lista: ",fruits[0])
#también existe IndexError cuando ocurre un out of range
#print(vegetables[len(vegetables)]) --> da error porque me paso en 1

#Unpacking List Items: Desempaquetado
first_fruit,second_fruit,thrith_fruit,*rest = fruits
print(first_fruit)
print(rest)
my_other_list = [38,1.9,"Asier","Salvo"]
age,height,name,surname = my_other_list
print(age,name)
age,height,*name = my_other_list
print(name)

#Slicing Items from a List
print(vegetables[:])
print(vegetables[0:2])
print(vegetables[-1])

#Modifying Lists:
#Podemos asignar valores nuevos a las listas:
print(fruits)
fruits[0] = "Plátano"
print(fruits)
print(fruits.count("Plátano"))
fruits.append("Plátano")
print(fruits.count("Plátano"))
print(fruits)

#Concatenar listas:
print(fruits+vegetables) 

#Checking Items in a List
print('banana' in fruits)
print('Plátano' in fruits)

#Adding Items to a List:
fruits.append('Mandarina')
print(fruits)

#Inserting Items into a List
fruits.insert(1,'Sandía')
print(fruits)

#Removing Items from a List: this method removes the first occurrence of the item in the list
fruits.remove('Plátano')
print(fruits)

#Removing Items Using Pop: The pop() method removes the specified index, (or the last item if index is not specified):
fruits.pop()
fruits.pop(-1)
print(fruits)

#Removing Items Using Del: The del keyword removes the specified index and it can also be used to delete items within index range. It can also delete the list completely
del fruits[-1]
fruits.append('Limón')
print(fruits)

#la gran diferencia del pop y del del es que con el pop podemos coger ese valor y sacarlo de la lista y guardarlo en otro sitio
#con del se elimina de la lista

#Clearing List Items: The clear() method empties the list:
fruits.clear()
print(fruits)
fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits)

new_fruits = fruits.copy()
print(new_fruits)
nueva_fruits = new_fruits
print(nueva_fruits)
print(new_fruits)
nueva_fruits.pop() #Esto afecta a ambas por la acción de = que hemos hecho, con copy se copia pero se vuelven independientes
print(nueva_fruits)
print(new_fruits)

#Joining Lists: There are several ways to join, or concatenate, two or more lists in Python.
#Plus Operator (+):
print(nueva_fruits+new_fruits)

#Joining using extend() method The extend() method allows to append list in a list
print(nueva_fruits.extend(new_fruits))
print(nueva_fruits)
print(new_fruits)
print(fruits)

#Finding Index of an Item: The index() method returns the index of an item in the list:
print(fruits.index('banana'))

#Reversing a List: The reverse() method reverses the order of a list
fruits.reverse()
print(fruits)

#Sorting List Items: To sort lists we can use sort() method or sorted() built-in functions.
# The sort() method reorders the list items in ascending order and modifies the original list.
# If an argument of sort() method reverse is equal to true, it will arrange the list in descending order.
#sort(): this method modifies the original list
print("Sort")
fruits.sort()
print(fruits)
fruits.sort(reverse=True)
print(fruits)

#sorted(): returns the ordered list without modifying the original list
print(sorted(fruits))
print(fruits)