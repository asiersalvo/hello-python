## Classes ##

class MyEmptyPerson:
    pass

print(MyEmptyPerson)
print(MyEmptyPerson())

#Class Constructor: In the examples above, we have created an object from the Person class.
# However, a class without a constructor is not really useful in real applications.
# Let us use constructor function to make our class more useful. Like the constructor function in Java or JavaScript,
# Python has also a built-in init() constructor function. The init constructor function has self parameter which is a reference to the current instance of the class

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

my_person = Person("Asier", 18)
print(my_person.name)
print(my_person.age)

#Object Methods:
# Objects can have methods. The methods are functions which belong to the object.

class Person2:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def walk (self):
        print(f"{self.name} está caminando.")

my_person2 = Person2("Asier", 18)
print(my_person2.name)
print(my_person2.age)
my_person2.walk()

#Object Default Methods:
# Sometimes, you may want to have default values for your object methods.
# If we give default values for the parameters in the constructor, we can avoid errors when we call or instantiate our class without parameters.

class Person3:
    def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'): #estos son valores por defecto
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.country = country
        self.city = city

    def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'

#Method to Modify Class Default Values:
# In the example below, the person class, all the constructor parameters have default values.
# In addition to that, we have skills parameter, which we can access using a method.
# Let us create add_skill method to add skills to the skills list.

class Person4:
    def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.country = country
        self.city = city
        self.skills = []

    def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'

    def add_skill(self, skill):
        self.skills.append(skill) #aquí estamos modificando ese valor del constructor en un método de la clase

#Inheritance: Using inheritance we can reuse parent class code.
# Inheritance allows us to define a class that inherits all the methods and properties from parent class.
# The parent class or super or base class is the class which gives all the methods and properties.
# Child class is the class that inherits from another or parent class. Let us create a student class by inheriting from person class.
class Student(Person4):
    pass

#como heredamos de person4 puedo acceder a sus cosas:
studiante = Student()
print(studiante.person_info()) #puedo usar el método de la clase padre

#We did not call the init() constructor in the child class.
# If we didn't call it then we can still access all the properties from the parent.
# But if we do call the constructor we can access the parent properties by calling super.
# We can add a new method to the child or we can override the parent class methods by creating the same method name in the child class.
# When we add the init() function, the child class will no longer inherit the parent's init() function.

class Student2(Person4):
    def __init__ (self, firstname='Asabeneh', lastname='Yetayeh',age=250, country='Finland', city='Helsinki', gender='male'):
        self.gender = gender
        super().__init__(firstname, lastname,age, country, city)
    def person_info(self):
        gender = 'He' if self.gender =='male' else 'She'
        return f'{self.firstname} {self.lastname} is {self.age} years old. {gender} lives in {self.city}, {self.country}.'
