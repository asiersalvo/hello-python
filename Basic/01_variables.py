# Variables:
my_string_variable = "Asier Salvo"
print(my_string_variable)
my_int_variable = 10
print(my_int_variable)
my_bool_variable = True
print(my_string_variable,my_int_variable,my_bool_variable)

my_str_int_variable = str(my_int_variable)
print(type(my_str_int_variable))
print(len(my_str_int_variable)) #len: para ver la longitud de un contenedor

#se pueden declarar variables en una sola línea:
first_name, last_name, country, age, is_married = 'Asier', 'Salvo', 'Spain', 38, False
print(first_name, last_name, country, age, is_married)

#input: para recibir un valor de entrada
nombre = input("¿Cual es tu nombre?: ")
print(nombre)

#Cambiado de tipo:
print(type(nombre))
nombre = 35
print(nombre)
print(type(nombre))

#Forzar el tipo:
address: str = "Mi dirección" #no se fuerza el tipo, es tipado debil
print(type(address))
address = 35
print(type(address))

#Converting one data type to another data type. We use int(), float(), str(), list, set
