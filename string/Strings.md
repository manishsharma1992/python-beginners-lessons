## Variable Name Convention

```python
message = 'Hello World'
print(message)
```

- by convention all variable names are lowercase.
- variable names should as descriptive as possible, what values they meant as a whole.
- if variable name has multiple words, we separate it with underscores `_`, for instance if your variable name is `bobbys_message` or `my_message`, this is common practice followed by all python developers.

```python
my_message = 'Hello World'
print(my_message)
```

```python
bobbys_message = 'My World'
print(bobbys_message)
```

---
## String quotes and escaping

```python
message = 'Bobby's World'
print(message)
```

the above python compiler gives below exception, because in message = ‘Bobby’s World‘, python sees it that Bobby is a string and rest of the characters after it is not a string, hence below exception

```bash
text<input>:1: SyntaxWarning: "is" with 'str' literal. Did you mean "=="?
  File "/Users/manishsharma/PycharmProjects/python-essentials/beginners-lessons/datatypes/strings.py", line 1
    message = 'Bobby's World
```

there are two ways to resolve this

- escape character
    ```python
    message = 'Bobby\'s World'
    ```
- double quote
    ```python
    message = "Bobby's World"
    ```

---

## Multiline String

You can have multiline string using triple double-quote string, for instance

```python
message = """A quick brown fox
jumps over a lazy dog"""
print(message)
```

```text
A quick brown fox
jumps over a lazy dog

Process finished with exit code 0
```

above is the output of the multiline string

---

## String length and indexing

### Length
  `len` function in python, is a built in function and it determines the length of a string, we can see in below example how the `len` function works

```python
message = 'Hello World'
print(len(message))
```

output

```text
11
Process finished with exit code 0
```

if we see in above output, `Hello` - 5 characters `World` - 5 characters and also in between `Hello World`, we have a space, so in all 11 characters, hence the output is 11

### Indexing
  Strings can be _indexed_ (subscripted), with the first character having index 0. There is no separate character type; a character is simply a string of size one:

```python
message = 'Hello World'
print(message[0])
```

the output is `H`

```text
H
Process finished with exit code 0
```

If you try to access index which is out of the bounds, for instance here its 0 - 10, and if we access index 11, then we get below error

```python
message = 'Hello World'
print(message[11])
```

output

```
Traceback (most recent call last):
  File "/Users/manishsharma/PycharmProjects/python-essentials/beginners-lessons/datatypes/strings.py", line 2, in <module>
    print(message[11])
          ~~~~~~~^^^^
IndexError: string index out of range
```

Indices may also be negative numbers, to start counting from the right, below is the visual representation of the `Hello World` string

| H    | e    | l   | l   | o   |     | W   | o   | r   | l   | d   |
| ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0    | 1    | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
| \-11 | \-10 | \-9 | \-8 | \-7 | \-6 | \-5 | \-4 | \-3 | \-2 | \-1 |

```python
message = 'Hello World'
print(message[-11])
```

```text
(.venv) manishsharma@MacBook-Air beginners-lessons % python string/strings.py  
H
```

as we can see that, `-11` is a negative index which is assigned to letter `H` 

Python’s negative indexing is a deliberate convenience feature, not an accident. It exists because accessing elements from the end of a sequence is extremely common, and writing len(s) - 1 repeatedly is both verbose and error-prone.

| Expression  | Equivalent   |
| ----------- | ------------ |
| message[-1] | message[n-1] |
| message[-2] | message[n-2] |
| message[-n] | message[0]   |
#### Why Python has it (design rationale)

Python didn’t invent this idea — Icon (1977) already had negative indexing for strings and lists, and later languages like Ruby and Perl adopted similar features. Guido van Rossum included it because it fits Python’s design goals:

- **Readability counts**
- **Practicality beats purity**
- **Simple is better than complex**

The most common operations on sequences are “give me the last item”, “give me everything except the last item”, and “give me the last N items”. Negative indexing makes these trivial and readable.

Guido has written at length about why Python uses **0-based indexing + half-open slices** (mainly so that adjacent slices join cleanly: `a[:i] + a[i:]` always reconstructs the original). Negative indexing is the natural complement of that system — it lets you express the same ideas cleanly when working from the other end.

**Real Advantage**

```python
s = "Hello World"

# Last character
s[-1]          # 'd'     vs  s[len(s)-1]

# Everything except the last character
s[:-1]         # 'Hello Worl'

# Last 5 characters
s[-5:]         # 'World'

# Reverse the sequence
s[::-1]        # 'dlroW olleH'

# All but the last 3 characters
s[:-3]
```

comparing it with java

```java
s.charAt(s.length() - 1);
s.substring(0, s.length() - 1);
s.substring(s.length() - 5);
```

The Python versions are shorter, clearer, and don’t require an explicit `len()` call. This becomes especially valuable when:

- The length is unknown or expensive to compute
- You’re writing slices in expressions
- You’re dealing with strings, lists, or tuples constantly (text processing, data munging, etc.)

Bottom line: Negative indexing exists because “get the last element” and “slice from the end” are everyday operations. Python optimizes for those cases instead of forcing you to always compute len(s) - k yourself.

---
## Slicing of String

- We will use below string representation in python to understand slicing of string, if you see below the index start from 0 as we see in Java too, but we also see negative index, we cannot have -0 which is 0, so we start from -1

- One thing which is little confusing about this is, first index is inclusive and last index is exclusive, for instance below is the representation of string in chars, if I wanted to extract a substring `Hello` , then I would write below 

### Visual Representation

| H    | e    | l   | l   | o   |     | W   | o   | r   | l   | d   |
| ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0    | 1    | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
| \-11 | \-10 | \-9 | \-8 | \-7 | \-6 | \-5 | \-4 | \-3 | \-2 | \-1 |

```python
message = 'Hello World'
print(message[0:5])
```

output

```text
(.venv) manishsharma@MacBook-Air beginners-lessons % python string/strings.py  
Hello
```


in our code print(message[0:5]), in square brackets

0 --> starting point  
5 --> ending point

we can also write without declaring a starting index, like this --> `[:7]`, so python by default, it takes `0` as a starting index. So now the output comes as `A quick`

```python
message = 'A quick brown fox jumps over a lazy dog'
print(message[:7])
```

output: 

```text
(.venv) manishsharma@MacBook-Air beginners-lessons % python string/strings.py  
A quick
```

same goes for last index --> `[36:]`, here we are print only `dog`

```python
message = 'A quick brown fox jumps over a lazy dog'
print(message[36:])
```

output:

```text
(.venv) manishsharma@MacBook-Air beginners-lessons % python string/strings.py   
dog
```

---
## Useful String methods

### Example #1: `lower` method

```python
message = 'Hello World'
print(message.lower())
```

```text
$ python string/strings.py
hello world
```

### Example #2: `upper` method

```python
message = 'Hello World'
print(message.upper())
```

```text
$ python string/strings.py
HELLO WORLD
```

### Example #3: `count` method

```python
message = 'Hello World'
print("'Hello' comes", message.count('Hello'), "time(s)")
```

```text
$ python string/strings.py
'Hello' comes 1 time(s)
```

```python
message = 'Hello World'
print("'l' comes", message.count('l'), "time(s)")
```

```text
$ python string/strings.py
'l' comes 3 time(s)
```

### Example #4: `find` method

```python
message = 'Hello World'
print("'World' is at index", message.find('World'))
```

```text
$ python string/strings.py
'World' is at index 6
```


### Example #5: `replace` method

```python
message = 'Hello World'
new_message = message.replace('World', 'Universe')
print(message)
print(new_message)
```

---
## String concatenation

### Basic String concatenation

#### Example #1: Introduction to String concatenation

```python
greeting = 'Hello'
name = 'Lucifer'

message = greeting + ' ' + name
print(message)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Hello Lucifer
```

#### Example #2: More real world scenario

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}  
sentence = 'My name is ' + str(person['first_name']) + ', ' + str(person['last_name']) + ' and I am ' + str(person['age']) + ' year\'s old'  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is John, Doe and I am 34 year's old
```

Now if you see for simple sentence like `My name is John, Doe and I am 34 year's old` we have to open and close multiple string literals at various places also we need to cast integer to string here in case of `age`, this takes a toll on code readability. So most developers abandon this approach of string concatenation.

### Better ways - Advanced String Concatenation

#### Example #1: Positional and keyword arguments

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is {}, {} and I am {} year\'s old'.format(person['first_name'], person['last_name'], person['age'])  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py
My name is John, Doe and I am 34 year's old
```

#### Example #2: Numbered placeholder formatting

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is {0}, {1} and I am {2} year\'s old'.format(person['first_name'], person['last_name'], person['age'])  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is John, Doe and I am 34 year's old
```

The above type of placeholder formatting is beneficial if you have repetitive placeholders, below example will guide in detail

```python
tag = 'h1'  
text = 'This is a headline'  
sentence = '<{0}>{1}</{0}>'.format(tag, text)  
print(sentence)  
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
<h1>This is a headline</h1>
```

#### Example #3: Accessing dictionary and list data

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is {0[last_name]}, {1[first_name]} and I am {2[age]} year\'s old'.format(person, person, person)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John and I am 34 year's old
```

But if you notice, we are passing same dictionary object `person` in format method 3 times, which is not correct, hence tweaking above code

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is {0[last_name]}, {0[first_name]} and I am {0[age]} year\'s old'.format(person)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John and I am 34 year's old
```

now if you see in format method we have passed single dictionary object `person` and tweaked our string to `'My name is {0[last_name]}, {0[first_name]} and I am {0[age]} year\'s old'` 

same we can do for `list`

```python
person_attribute_list = ['John', 'Doe', 34]  
sentence = 'My name is {0[1]}, {0[0]} and I am {0[2]} year\'s old'.format(person_attribute_list)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John and I am 34 year's old
```

#### Example #4: Accessing attributes and object - Attributes

```python
class Person:  
    def __init__(self, first_name, last_name, age):  
        self.first_name = first_name  
        self.last_name = last_name  
        self.age = age  
  
person_obj = Person('John', 'Doe', '34')  
sentence = 'My name is {0.last_name}, {0.first_name} and I am {0.age} year\'s old'.format(person_obj)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John and I am 34 year's old
```

#### Example #5: Accessing attributes and object - Keyword Arguments

```python
sentence = 'My name is {last_name}, {first_name} amd I am {age} year\'s old'.format(last_name='Doe', first_name='John', age=34)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John amd I am 34 year's old
```

In the above example, we usually use this approach when we are printing dictionary, because its little bit more readable

#### Example #6: Formatting strings using whole numbers, decimals and strings, using dictionary

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}
sentence = 'My name is {last_name}, {first_name} and I am {age} year\'s old'.format(**person)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is Doe, John and I am 34 year's old
```

In Python the ** in a function call is dictionary unpacking (also called keyword argument unpacking). It takes a dictionary and expands it into named arguments for the function.

the above code is exactly equivalent to writing 
```python
sentence = 'My name is {last_name}, {first_name} and I am {age} year\'s old'.format(
    last_name=person["last_name"],
    first_name=person["first_name"],
    age=person["age"]
)
```

The ** simply unpacks the dictionary so that each key becomes a keyword argument name and each value becomes the corresponding argument.

**Why Python Uses it?**

Python supports two kinds of unpacking when calling functions:

|Syntax|Unpacks|Into|
|---|---|---|
|*iterable|list / tuple / etc.|positional arguments|
|**mapping|dictionary|keyword (named) arguments|
```python
def greet(first, last, age):
    print(f"{first} {last} is {age}")

data = {"first": "Manish", "last": "Sharma", "age": 34}
greet(**data)          # unpacks as keyword arguments

numbers = [1, 2, 3]
print(*numbers)        # unpacks as positional arguments → print(1, 2, 3)
```

This is purely a language feature for convenient argument passing. It has no relation to memory addresses or pointers.

**Comparison with C++ / Java**:

|Language|Meaning of **|
|---|---|
|C++|Pointer-to-pointer (or dereference of a pointer)|
|Java|Not used (no pointers)|
|Python|Dictionary unpacking into keyword arguments|
#### Example #7: Formatting strings using loops

```python
for i in range(0, 10):  
    sentence = 'Value: {}'.format(i)  
    print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Value: 0  
Value: 1  
Value: 2  
Value: 3  
Value: 4  
Value: 5  
Value: 6  
Value: 7  
Value: 8  
Value: 9
```

As you see we have only 1 digit, if I want to make above code to print two digits by padding 0, something like `01, 02, ...., 09`, we can modify above code from `sentence = 'Value: {}'.format(i)` to `sentence = 'Value: {:02}'.format(i)` 

```python
for i in range(0, 10):  
    sentence = 'Value: {:02}'.format(i)  
    print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Value: 00  
Value: 01  
Value: 02  
Value: 03  
Value: 04  
Value: 05  
Value: 06  
Value: 07  
Value: 08  
Value: 09
```

#### Example #8: Formatting strings with floats and decimals

```python
pi = 3.14159265  
sentence = 'Pi is equal to {}'.format(pi)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Pi is equal to 3.14159265
```

now we can see the value of pi has 8 decimal places, but what if I want to print the value of pi to only two decimal places, by changing `'Pi is equal to {}'.format(pi)` to `'Pi is equal to {:.2f}'.format(pi)`

```python
pi = 3.14159265  
sentence = 'Pi is equal to {:.2f}'.format(pi)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Pi is equal to 3.14
```

- It rounds the number to 2 decimal places.
- It always shows exactly 2 digits after the decimal (even if they are zeros).

**Full Picture**

```python
'{:.2f}'.format(pi)
#   ↑   ↑
#   |   └─ format type (fixed-point float)
#   └───── precision (2 decimal places)
```

**Breakdown of {:.2f}**

| Part | Meaning                                                                         |
| ---- | ------------------------------------------------------------------------------- |
| :    | Starts the format specification (everything after : is formatting instructions) |
| .2   | Precision — show exactly 2 digits after the decimal point                       |
| f    | Format type — fixed-point floating-point notation                               |
**More Examples**

```python
value = 3.14159265

'{:.2f}'.format(value)    # '3.14'
'{:.4f}'.format(value)    # '3.1416'
'{:.0f}'.format(value)    # '3'      (no decimal places)
'{:.2f}'.format(3.1)      # '3.10'   (pads with zero)
'{:.2f}'.format(10)       # '10.00'
```

**Other common format types (for reference)**

| Specifier | Meaning             | Example (3.14159) |
| --------- | ------------------- | ----------------- |
| f         | Fixed-point         | 3.14              |
| e         | Scientific notation | 3.14e+00          |
| g         | General (auto)      | 3.14              |
| %         | Percentage          | 314.16%           |
| d         | Integer             | (for ints only)   |
#### Example #9: Formatting big integers to string

```python
sentence = '1 GB (binary) is equal to {:,} bytes\n1 GB (decimal) is equal to {:,} bytes'.format(1024**3, 1000**3)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
1 GB (binary) is equal to 1,073,741,824 bytes  
1 GB (decimal) is equal to 1,000,000,000 bytes
```


1. `1000**3` OR `1024**3` — the power operator, 
   
   In Python, ** is the exponentiation (power) operator.

| Expression | Meaning | Result        |
| ---------- | ------- | ------------- |
| 10**2      | 10²     | 100           |
| 2**10      | 2¹⁰     | 1024          |
| 1000**2    | 1000²   | 1_000_000     |
| 1000**3    | 1000³   | 1_000_000_000 |
This is just arithmetic. It has nothing to do with pointers or string formatting.

(In Java you would write `Math.pow(1000, 2)` or `1000 * 1000`.)

2. `{:,}` — thousands separator
   
   ```python
   '{:,}'.format(1000000)   # → '1,000,000'
   ```
   
   The format specifier `{:,}` tells Python:
   
   - Format the number as an integer (or float)
   - Insert a **comma as a thousands separator** every three digits from the right

Python’s format mini-language supports this directly. When it sees the, inside the format specification, it automatically groups the digits in sets of three and inserts the separator. You don’t have to write any extra logic.

#### Example #10: Formatting dates

```python
from datetime import datetime  
from zoneinfo import ZoneInfo

my_date = datetime(1992, 1, 26, 8, 30, 26, 367, tzinfo=ZoneInfo('Asia/Tokyo'))  
print(my_date)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
1992-01-26 08:30:26.000367+09:00
```

```python
from datetime import datetime  
from zoneinfo import ZoneInfo

my_date = datetime(1992, 1, 26, 8, 30, 26, 367, tzinfo=ZoneInfo('Asia/Tokyo'))  
sentence = '{:%B %d, %Y}'.format(my_date)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
January 26, 1992
```

[Date Format Codes](https://docs.python.org/3/library/datetime.html#format-codes)
`'{:%B %d, %Y}'.format(my_date)` above is the attached link to the datetime format codes

**More Advanced Date Formatting**

```python
from datetime import datetime  
from zoneinfo import ZoneInfo

sentence = '{0:%B %d, %Y} fell on {0:%A} and was the {0:%j} day of the year'.format(my_date)  
print(sentence)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
January 26, 1992 fell on Sunday and was the 026 day of the year
```


