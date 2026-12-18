from datetime import datetime
from zoneinfo import ZoneInfo

divider = '================'
new_line = '\n'
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}

print(divider, "Introduction to String concatenation", divider)
greeting = 'Hello'
name = 'Lucifer'
message = greeting + ' ' + name
print(message)
print(new_line)

print(divider, "More real world scenario", divider)
sentence = 'My name is ' + str(person['first_name']) + ', ' + str(person['last_name']) + ' and I am ' + str(person['age']) + ' year\'s old'
print(sentence)
print(new_line)

print(divider, "Positional and keyword arguments", divider)
sentence = 'My name is {}, {} and I am {} year\'s old'.format(person['first_name'], person['last_name'], person['age'])
print(sentence)
print(new_line)

print(divider, "Numbered placeholder formatting", divider)
sentence = 'My name is {0}, {1} and I am {2} year\'s old'.format(str(person['last_name']).upper(), person['first_name'], person['age'])
print(sentence)
print(new_line)

tag = 'h1'
text = 'This is a headline'
sentence = '<{0}>{1}</{0}>'.format(tag, text)
print(sentence)
print(new_line)

print(divider, "Accessing dictionary and list data - dictionary", divider)
sentence = 'My name is {0[last_name]}, {1[first_name]} and I am {2[age]} year\'s old'.format(person, person, person)
print(sentence)
print(new_line)

print(divider, "Accessing dictionary and list data - dictionary - tweaked", divider)
sentence = 'My name is {0[last_name]}, {0[first_name]} and I am {0[age]} year\'s old'.format(person)
print(sentence)
print(new_line)

print(divider, "Accessing dictionary and list data - list", divider)
person_attribute_list = ['John', 'Doe', 34]
sentence = 'My name is {0[1]}, {0[0]} and I am {0[2]} year\'s old'.format(person_attribute_list)
print(sentence)
print(new_line)

print(divider, "Accessing attributes and object - Attributes", divider)
class Person:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

person_obj = Person('John', 'Doe', '34')
sentence = 'My name is {0.last_name}, {0.first_name} and I am {0.age} year\'s old'.format(person_obj)
print(sentence)
print(new_line)

print(divider, "Accessing attributes and object - Keyword Arguments", divider)
sentence = 'My name is {last_name}, {first_name} and I am {age} year\'s old'.format(last_name='Doe', first_name='John', age=34)
print(sentence)
print(new_line)

print(divider, "Formatting strings using whole numbers, decimals and strings, using dictionary", divider)
sentence = 'My name is {last_name}, {first_name} and I am {age} year\'s old'.format(**person)
print(sentence)
print(new_line)

print(divider, "Formatting strings using loops - without formatting", divider)
for i in range(0, 10):
    sentence = 'Value: {}'.format(i)
    print(sentence)
print(new_line)

print(divider, "Formatting strings using loops - with formatting", divider)
for i in range(0, 10):
    sentence = 'Value: {:02}'.format(i)
    print(sentence)
print(new_line)

print(divider, "Formatting strings with floats and decimals", divider)
pi = 3.14159265
sentence = 'Pi is equal to {}'.format(pi)
print(sentence)
print(new_line)

print(divider, "Formatting strings with floats and decimals", divider)
pi = 3.14159265
sentence = 'Pi is equal to {:.2f}'.format(pi)
print(sentence)
print(new_line)

print(divider, "Formatting strings with floats and decimals", divider)
sentence = '1 GB (binary) is equal to {:,} bytes\n1 GB (decimal) is equal to {:,} bytes'.format(1024**3, 1000**3)
print(sentence)
print(new_line)

print(divider, "Date formatting", divider)
my_date = datetime(1992, 1, 26, 8, 30, 26, 367, tzinfo=ZoneInfo('Asia/Tokyo'))
sentence = '{:%B %d, %Y}'.format(my_date)
print(sentence)
print(new_line)

print(divider, "Date formatting - Advanced", divider)
sentence = '{0:%B %d, %Y} fell on {0:%A} and was the {0:%j} day of the year'.format(my_date)
print(sentence)
print(new_line)