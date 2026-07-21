## Exception handling ##
"""
Python uses try and except to handle errors gracefully.
A graceful exit (or graceful handling) of errors is a simple programming idiom - a program detects a serious error condition and "exits gracefully",
in a controlled manner as a result. Often the program prints a descriptive error message to a terminal or log as part of the graceful exit,
this makes our application more robust. The cause of an exception is often external to the program itself. An example of exceptions could be an incorrect input,
wrong file name, unable to find a file, a malfunctioning IO device. Graceful handling of errors prevents our applications from crashing.
"""
try: #parte donde probamos nuestro código
    print(1+1)
except Exception as e: #parte donde gestionamos la excepción
    print("Tenemos un error")
    print(e)
else: #parte que se ejecuta si no hay excepción
    print("Casi el final")
finally: #se ejecuta siempre al final
    print("El final")

try:
    print(1+1)
    print(1+'1')
except ValueError as e: #esto da error porque es un tipo TypeError y no ValueError, entonces no se puede gestionar con excepción de error
    print(e)
    print('TypeError error')
except Exception as e:
    print(e)
else: #parte que se ejecuta si no hay excepción
    print("Casi el final")
finally: #se ejecuta siempre al final
    print("El final")

__annotations__