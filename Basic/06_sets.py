## SETS ##
"""
Set is a collection of items. Let me take you back to your elementary or high school Mathematics lesson.
The Mathematics definition of a set can be applied also in Python. Set is a collection of unordered and un-indexed distinct elements.
In Python set is used to store unique items, and it is possible to find the union, intersection, difference, symmetric difference, subset,
super set and disjoint set among sets.
"""
my_set = set()
#my_other_set = {} --> esto no crea un set sino un diccionario, para crear un set así siempre tiene que estar definido
my_other_set = {38,1.9,"Asier","Salvo"}
print(my_set)
print(my_other_set)
fruits = {'banana', 'orange', 'mango', 'lemon'}
print(len(fruits))

#Checking an Item: To check if an item exist in a list we use in membership operator.
print('Salvo' in fruits)
print('Salvo' in my_other_set)

#Adding Items to a Set: Once a set is created we cannot change any items and we can also add additional items.
# · add() para añadir solo uno
fruits.add('mandarina')
print(fruits)
# · update() para añadir más de uno a la vez (tiene que ser una lista update([]) )
fruits.update(['melon','sandía'])
print(fruits)

#Removing Items from a Set:
# · remove() --> elimina el elemento pero si no lo encuentra levanta un error
fruits.remove('melon')
print(fruits)
# · discard() --> elimina sin levantar error
fruits.discard('melon')
print(fruits)
# · pop() --> eliminar un elemento al azar y lo retorna. The pop() methods remove a random item from a list and it returns the removed item.
my_deleted_element = fruits.pop()
print(my_deleted_element)
print(fruits)

#Clearing Items in a Set: If we want to clear or empty the set we use clear method.
#Deleting a Set: If we want to delete the set itself we use del operator.

#Converting List to Set: We can convert list to set and set to list. Converting list to set removes duplicates and only unique items will be reserved.
my_list = [35,35,35,33,32,'Asier','Salvo']
my_new_set = set(my_list)
print(my_new_set) #{32, 33, 35, 'Asier', 'Salvo'}

#Joining Sets: We can join two sets using the union() or update() method or | symbol
whole_numbers = {0, 1, 3, 4, 5, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
# · Union This method returns a new set
print(whole_numbers.union(even_numbers)) #no se concatenan porque no se repiten los elementos
# · Update This method inserts a set into a given set
whole_numbers.update(even_numbers)
print(whole_numbers)
print(even_numbers)

#Finding Intersection Items: Intersection returns a set of items which are in both the sets or using & symbol.
print(even_numbers & whole_numbers)
print(even_numbers.intersection(whole_numbers))

#Checking Subset and Super Set: A set can be a subset or super set of other sets:
# · Subset: issubset()
# · Super set: issuperset
print(even_numbers.issubset(whole_numbers)) #true
print(whole_numbers.issuperset(even_numbers)) #true
print(even_numbers.issuperset(whole_numbers)) #false
print(whole_numbers.issubset(even_numbers)) #false

#Checking the Difference Between Two Sets: It returns the difference between two sets or using - symbol
print(whole_numbers.difference(even_numbers))

#Finding Symmetric Difference Between Two Sets: 
# It returns the symmetric difference between two sets.
# It means that it returns a set that contains all items from both sets, except items that are present in both sets, mathematically: (A\B) ∪ (B\A)
new_set_simetric = whole_numbers.symmetric_difference(even_numbers)
print(new_set_simetric)

#Joining Sets: If two sets do not have a common item or items we call them disjoint sets. We can check if two sets are joint or disjoint using isdisjoint() method
print(whole_numbers.isdisjoint(even_numbers))