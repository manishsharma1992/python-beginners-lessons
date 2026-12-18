## Variable Name Convention

```python
message = 'Hello World'
print(message)
```

- by convention all variable names are lowercase.
- variable names should as descriptive as possible, what values they meant as a whole.
- if variable name has multiple words, we separate it with underscores (_), for instance if your variable name is `bobbys_message` or `my_message`, this is common practice followed by all python developers.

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

```bash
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

```shell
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

```shell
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

```shell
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

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python string/strings.py  
A quick
```

same goes for last index --> `[36:]`, here we are print only `dog`

```python
message = 'A quick brown fox jumps over a lazy dog'
print(message[36:])
```

output:

```shell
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

```shell
$ python string/strings.py
hello world
```

### Example #2: `upper` method

```python
message = 'Hello World'
print(message.upper())
```

```shell
$ python string/strings.py
HELLO WORLD
```

### Example #3: `count` method

```python
message = 'Hello World'
print("'Hello' comes", message.count('Hello'), "time(s)")
```

```shell
$ python string/strings.py
'Hello' comes 1 time(s)
```

```python
message = 'Hello World'
print("'l' comes", message.count('l'), "time(s)")
```

```shell
$ python string/strings.py
'l' comes 3 time(s)
```

### Example #4: `find` method

```python
message = 'Hello World'
print("'World' is at index", message.find('World'))
```

```shell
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

```shell
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
Hello Lucifer
```

```python
person = {'age': 34, 'first_name': 'John', 'last_name': 'Doe'}  
sentence = 'My name is ' + str(person['first_name']) + ', ' + str(person['last_name']) + ' and I am ' + str(person['age']) + ' year\'s old'  
print(sentence)
```

```shell
manishsharma@MacBook-Air python-beginners-lessons % python string/formatting.py  
My name is John, Doe and I am 34 year's old
```

Now if you see for simple sentence like `My name is John, Doe and I am 34 year's old` we have to open and close multiple string literals at various places also we need to cast integer to string here in case of `age`, this takes a toll on code readability. So most developers abandon this approach of string concatenation.

### Better ways - String Concatenation
