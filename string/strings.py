message = 'Hello World'
divider = '==============='

# printing the message as it is
print(message)

# print character 'W' in a string
print(message[6])

print(divider + "Basic Slicing")

## Basic Slicing
### Slicing of strings str[start:end]

# print only string 'World'
print(message[6:]) # if we don't specify end index, by-default python assumes end of the string

# print only string 'Hello'
print(message[:6]) #if we don't specify start index, by-default python assumes start of the string

print(divider + "Advance Slicing")
## Advance Slicing
### Slicing of strings str[start:end:step]
"""
| Parameter | Meaning                   | Default (step > 0) | Default (step < 0)                                       |
| --------- | ------------------------- | ------------------ | -------------------------------------------------------- |
| start     | Inclusive start index     | 0                  | len(sequence) - 1 (i.e. last element)                    |
| end       | Exclusive end index       | len(sequence)      | before the first element (effectively -len-1 or similar) |
| step      | Increment between indices | 1                  | —                                                        |
"""

url = 'https://www.google.com'

#Visual Representation of string or list with positive and negative indexes
"""
| h    | t    | t    | p    | s    | :    | /    | /    | w    | w    | w    | .    | g    | o   | o   | g   | l   | e   | .   | c   | o   | m   |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0    | 1    | 2    | 3    | 4    | 5    | 6    | 7    | 8    | 9    | 10   | 11   | 12   | 13  | 14  | 15  | 16  | 17  | 18  | 19  | 20  | 21  |
| -22  | -21  | -20  | -19  | -18  |  -17 |  -16 |  -15 |  -14 |  -13 |  -12 |  -11 |  -10 |  -9 |  -8 |  -7 |  -6 |  -5 |  -4 |  -3 |  -2 |  -1 |
"""

# print the url as it is
print(url)

# print the reversed url
print(url[::-1])

# print the top level domain
print(url[-3:])

# print the url without 'https://'
print(url[8:])

#print the url without 'https://' and top domain
print(url[-10:18])

print(divider + "Useful string methods")
## Useful string methods

## print 'Hello World' in lowercase
print(message.lower())

## print 'Hello World' in uppercase
print(message.upper())

## print how many times string 'Hello' comes into string 'Hello World'
print("'Hello' comes", message.count('Hello'), "time(s)")
print("'l' comes", message.count('l'), "time(s)")

## print the index where the str 'World' is
print("'World' is at index", message.find('World'))
print("'o' is at index", message.find('o'))

# replace method
new_message = message.replace('World', 'Universe')
print(new_message)

## String concatenation
greeting = 'Hello'
name = 'Lucifer'

message = greeting + ', ' + name + '. Welcome!'
print(message)

### Formatted string
message = '{}, {}. Welcome!'.format(greeting, name)
print(message)
