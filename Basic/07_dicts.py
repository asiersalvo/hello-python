### Dictionaries ###
"""
Dictionaries
A dictionary is a collection of unordered, modifiable(mutable) paired (key: value) data type.
"""
my_dict = dict()
print(my_dict)
print(type(my_dict))
my_dict = {"Nombre":"Asier","Apellido":"Salvo","Edad":38}
print(my_dict)
person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}
#The dictionary above shows that a value could be any data types:string, boolean, list, tuple, set or a dictionary.
print(person)

#Dictionary Length: It checks the number of 'key: value' pairs in the dictionary.
print(len(person))

#Accessing Dictionary Items: We can access Dictionary items by referring to its key name.
print(person['first_name'])
#print(person['city']) #error porque la clave city no existe
#Accessing an item by key name raises an error if the key does not exist.
#To avoid this error first we have to check if a key exist or we can use the get method.
#The get method returns None, which is a NoneType object data type, if the key does not exist.
print(person.get('city')) #None

#Adding Items to a Dictionary: We can add new key and value pairs to a dictionary
person['work'] = True
person['work_expecification'] = {'company_name':'viewnext','company_city':'Ourense'}
print(person)

#Modifying Items in a Dictionary: We can modify items in a dictionary
person['work'] = False
print(person)

#Checking Keys in a Dictionary: We use the in operator to check if a key exist in a dictionary
print('work' in person) #--> busca claves (no valor)
print('works' in person)

#Removing Key and Value Pairs from a Dictionary
# · pop(key): removes the item with the specified key name:
# · popitem(): removes the last item
# · del: removes an item with specified key name
print(person.popitem())
print(person)
print(person.pop('work'))
print(person)

#Changing Dictionary to a List of Items: The items() method changes dictionary to a list of tuples.
print(my_dict.items())

#Clearing a Dictionary: If we don't want the items in a dictionary we can clear them using clear() method
my_dict.clear()
print(my_dict)

#Deleting a Dictionary: If we do not use the dictionary we can delete it completely
del my_dict

#Copy a Dictionary: We can copy a dictionary using a copy() method. Using copy we can avoid mutation of the original dictionary.
my_dict = person.copy()
print(my_dict)
print(person)

#Getting Dictionary Keys as a List: The keys() method gives us all the keys of a a dictionary as a list.
print(person.keys())

#Getting Dictionary Values as a List: The values method gives us all the values of a a dictionary as a list.
print(person.values())
print("\n")
print(person.items())
print("\n")

#fromkeys nos permite crear un diccionario vacío:
#tanto desde cero poniendo nosotros las claves:
my_new_dict = dict.fromkeys(('first_name','last_name'))
print(my_new_dict)
#como si copiamos las claves de otro diccionario que existe ya:
my_new_dict2 = dict.fromkeys(person)
print(my_new_dict2)
my_new_dict3 = dict.fromkeys(person,'XX')
print(my_new_dict3)
print("\n")
#Puedo convertir el diccionario en listas, tuplas o sets:
print(list(person)) #si no indicamos nada cogerá solamente las claves
print(list(person.values())) #así cogemos los valores para hacer la lista
print(tuple(person))
print(set(person))