divider = '============='
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is ' + str(person['first_name']) + ', ' + str(person['last_name']) + ' and I am ' + str(person['age']) + ' year\'s old'
print(sentence)

"""
class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def __str__(self):
        return 'First Name: {}\nLast Name: {}\nAge: {}'.format(self.first_name, self.last_name, self.age)

person = Person('John', 'Doe', '34')
print(person.__str__())
"""
