## Tuples ##
"""
A tuple is a collection of different data types which is ordered and unchangeable (immutable). Tuples are written with round brackets, ().
Once a tuple is created, we cannot change its values. We cannot use add, insert, remove methods in a tuple because it is not modifiable (mutable).
Unlike list, tuple has few methods. Methods related to tuples:

    · tuple(): to create an empty tuple
    · count(): to count the number of a specified item in a tuple
    · index(): to find the index of a specified item in a tuple
    · + operator: to join two or more tuples and to create a new tuple

"""
my_tuple = tuple()
my_other_tuple = ()
print(my_tuple)
print(my_other_tuple)

fruits = ('banana', 'orange', 'mango', 'lemon')
print(fruits)
print(len(fruits))
print(fruits[0])
print(fruits[-1])

#Count
print(fruits.count('banana'))
#Index
print(fruits.index('banana'))

#Slicing tuples:
print(fruits[:])
print(fruits[:-2])
print(fruits[-2:])

#Changing Tuples to Lists: We can change tuples to lists and lists to tuples.
# Tuple is immutable if we want to modify a tuple we should change it to a list.

my_tuple = ('Asier','Salvo')
print(fruits+my_tuple)
my_sum_tuple = my_tuple + fruits
print(my_sum_tuple)
print(fruits)
print(my_tuple)
print(list(my_sum_tuple))
print(my_sum_tuple)
my_list_tuple = list(my_sum_tuple)
print(my_list_tuple)

#Checking an Item in a Tuple: We can check if an item exists or not in a tuple using in, it returns a boolean.
print('Asier' in my_sum_tuple)
print(type(my_sum_tuple))

#Deleting Tuples: It is not possible to remove a single item in a tuple but it is possible to delete the tuple itself using del.
del my_sum_tuple
print(my_sum_tuple)