# Datatypes

Python does not have primitive data types in the way Java does.

In Java you have a clear split:

- Primitive types (`byte`, `short`, `int`, `long`, `float`, `double`, `boolean`, `char`) — fixed size, stored on the stack, not objects
- Reference types — objects stored on the heap

In Python **everything is an object**. There are no primitive types. Even `int`, `float`, `bool`, and `str` are full objects with methods.

## Python’s built-in types vs Java primitives

| Java primitive | Size / Range (approx.)      | Python equivalent    | Notes                   |
| -------------- | --------------------------- | -------------------- | ----------------------- |
| byte           | 1 byte (−128 to 127)        | No direct equivalent | Use int or array('b')   |
| short          | 2 bytes (−32,768 to 32,767) | No direct equivalent | Use int                 |
| int            | 4 bytes (−2³¹ to 2³¹−1)     | int                  | Unlimited precision     |
| long           | 8 bytes                     | int                  | Same type as above      |
| float          | 4 bytes (single precision)  | No exact match       | Python float is double  |
| double         | 8 bytes (IEEE 754)          | float                | 64-bit double precision |
| boolean        | 1 bit / 1 byte              | bool                 | Subclass of int         |
| char           | 2 bytes (UTF-16)            | str of length 1      | No separate char type   |
### Key difference

1. `int` — arbitrary precision
   
   Python’s int has no fixed size. It grows as needed:
   
```python
x = 2**1000          # fine
print(x.bit_length())  # 1001 bits
```   

2. `float` — 64-bit double
   
   Python’s float is an IEEE 754 double-precision floating-point number (same as Java’s double):
   
   - Approximately 15–17 decimal digits of precision
   - Range roughly ±1.8 × 10³⁰⁸

#### How Python stores them

- Every value is a full Python object (with a type pointer, reference count, and value).
- Small integers (−5 to 256) are interned (cached) for performance.
- Larger integers are allocated on the heap and can grow.
- Floats are fixed-size 64-bit objects.
- There is no stack-allocated primitive like in Java/C++.

3. `BigInteger` → Python’s built-in `int`
   
   Python’s int already has arbitrary precision. There is no separate BigInteger class because the normal integer type does the same job.
   
```python
# Java: new BigInteger("123456789012345678901234567890")
x = 123456789012345678901234567890
print(x ** 100)          # works fine, no overflow
print(x.bit_length())    # number of bits used
```

| Feature             | Java BigInteger | Python int     |
| ------------------- | --------------- | -------------- |
| Arbitrary precision | Yes             | Yes (built-in) |
| Separate class      | Yes             | No need        |
| Overflow            | Never           | Never          |

4. `BigDecimal` → `decimal.Decimal`
   
   Python does not have a built-in decimal type with arbitrary precision in the core language, but the standard library provides exactly this:

```python
from decimal import Decimal, getcontext

# Java: new BigDecimal("0.1")
a = Decimal("0.1")
b = Decimal("0.2")
print(a + b)             # 0.3   (exact)

# Control precision
getcontext().prec = 50
print(Decimal(1) / Decimal(3))
```

### Examples of integer and floats

#### Arithmetic Operations

```python
addition = 3 + 2 # Addition returns the sum of two numbers.
subtraction = 3 - 2 # Subtraction returns the difference between two numbers.
multiplication = 3 * 2 # Multiplication returns the product of two numbers.
division = 3 / 2 # Division returns a float result, even if both operands are integers.
floor_division = 3 // 2 # Floor division returns the largest integer less than or equal to the division result.
exponentiation = 3 ** 2 # Exponentiation raises the number to the power of the exponent.
modulus = 3 % 2 # Modulus returns the remainder of the division.

print("Addition:", addition, type(addition))

print("Subtraction:", subtraction, type(subtraction))

print("Multiplication:", multiplication, type(multiplication))

print("Division:", division, type(division))

print("Floor Division:", floor_division, type(floor_division))

print("Exponentiation:", exponentiation, type(exponentiation))

print("Modulus:", modulus, type(modulus))
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
Addition: 5 <class 'int'>
Subtraction: 1 <class 'int'>
Multiplication: 6 <class 'int'>
Division: 1.5 <class 'float'>
Floor Division: 1 <class 'int'>
Exponentiation: 9 <class 'int'>
Modulus: 1 <class 'int'>
```

#### Incrementing a integer

##### Incrementing by addition

```python
num = 1;
num += 1 # Incrementing the value of num by 1.
print("Incremented num:", num, type(num))
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py 
Incremented num: 2 <class 'int'>
```

##### Incrementing by multiplication

```python
num = 3
num *= 3 # Multiplication assignment operator multiplies the variable by a value and assigns the result back to the variable.
print("Multiplication Assignment (num *= 3):", num)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
Multiplication Assignment (num *= 3): 9
```

#### BODMAS - Order of Operations in Python (highest to lowest)

| Priority | Operators               | Name / Meaning                                   | Associativity |
| -------- | ----------------------- | ------------------------------------------------ | ------------- |
| 1        | `()`                    | Brackets / Parentheses                           | —             |
| 2        | `**`                    | Exponentiation (Orders)                          | Right-to-left |
| 3        | `+x, -x, ~x`            | Unary plus, minus, bitwise NOT                   | —             |
| 4        | `*, /, //, %`           | Multiplication, Division, Floor Division, Modulo | Left-to-right |
| 5        | `+, -`                  | Addition, Subtraction                            | Left-to-right |
| 6        | `<<, >>`                | Bitwise shifts                                   | Left-to-right |
| 7        | `&`                     | Bitwise AND                                      | Left-to-right |
| 8        | `^`                     | Bitwise XOR                                      | Left-to-right |
| 9        | `\|`                    | Bitwise OR                                       | Left-to-right |
| 10       | Comparisons, `in`, `is` | Relational / membership                          | —             |
| 11       | `not`                   | Logical NOT                                      | —             |
| 12       | `and`                   | Logical AND                                      | Left-to-right |
| 13       | `or`                    | Logical OR                                       | Left-to-right |
##### BODMAS in practice

###### B – Brackets

```python
print(2 + 3 * 4)       # 14   (multiplication first)
print((2 + 3) * 4)     # 20   (brackets first)
```

###### O – Orders (Exponentiation)

```python
print(2 ** 3 ** 2)     # 512  (right-to-left: 2**(3**2) = 2**9)
print((2 ** 3) ** 2)   # 64
print(2 ** 3 * 2)      # 16   (exponent first, then multiply)
```

###### DM – Division and Multiplication (same priority, left to right)

```python
print(10 / 2 * 5)      # 25.0
print(10 * 2 / 5)      # 4.0
print(10 // 3)         # 3    (floor division)
print(10 % 3)          # 1    (modulo)
```

###### AS – Addition and Subtraction (same priority, left to right)

```python
print(10 - 3 + 2)      # 9
print(10 + 3 - 2)      # 11
```

###### Combined examples

```python
print(2 + 3 * 4 ** 2)          # 50   → 2 + 3 * 16 = 2 + 48
print((2 + 3) * 4 ** 2)        # 80
print(10 - 2 ** 3 + 4 * 2)     # 10   → 10 - 8 + 8
print(100 / 10 * 2 + 5)        # 25.0 → (100/10)*2 + 5
```

#### Built-in functions for integer and float

##### `abs` - function

```python
num = -3
print("Absolute value of num:", abs(num)) # Absolute value returns the non-negative value of a number.
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
Absolute value of num: 3
```

##### `round` - function

```python
pi = 3.14159265359
print("Rounded value of pi:", round(pi)) # Rounding returns the nearest integer or specified decimal places.
print("Rounded value of pi to 2 decimal places:", round(pi, 2)) # Rounding returns the nearest integer or specified decimal places.
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
Rounded value of pi: 3
Rounded value of pi to 2 decimal places: 3.14
```

#### Comparison Operators

```python
equals = 3 == 2 # Equality operator checks if two values are equal.
not_equals = 3 != 2 # Inequality operator checks if two values are not equal.
greater_than = 3 > 2 # Greater than operator checks if the left value is greater than the right value.
less_than = 3 < 2 # Less than operator checks if the left value is less than the right value.
greater_than_or_equal = 3 >= 2 # Greater than or equal operator checks if the left value is greater than or equal to the right value.
less_than_or_equal = 3 <= 2 # Less than or equal operator checks if the left value is less than or equal to the right value.

print("Equals: 3 == 2:", equals)
print("Not Equals: 3 != 2:", not_equals)
print("Greater Than: 3 > 2:", greater_than)
print("Less Than: 3 < 2:", less_than)
print("Greater Than or Equal: 3 >= 2:", greater_than_or_equal)
print("Less Than or Equal: 3 <= 2:", less_than_or_equal)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
Equals: 3 == 2: False
Not Equals: 3 != 2: True
Greater Than: 3 > 2: True
Less Than: 3 < 2: False
Greater Than or Equal: 3 >= 2: True
Less Than or Equal: 3 <= 2: False
```

##### Python handles comparison differently from Java.

**Quick comparison**

| Operation            | Java                | Python                                        |
| -------------------- | ------------------- | --------------------------------------------- |
| Reference / identity | ==                  | is                                            |
| Value equality       | .equals()           | ==                                            |
| Not equal            | ! / !=              | !=                                            |
| Default for objects  | == checks reference | == checks identity (unless __eq__ is defined) |
1. `==` in Python = value equality
   In Python, == calls the special method __eq__ and checks whether two objects are equal in value.

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)    # True   (same content)
print(a is b)    # False  (different objects)
```

```python
x = "hello"
y = "hello"
print(x == y)    # True
```

This is the opposite of Java, where == checks reference and .equals() checks value.

2. `is` in Python = reference / identity check
   
   `is` checks whether two variables point to the exact same object in memory (like Java’s == for objects).

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)    # True   (same object)
print(a is c)    # False  (different objects)
print(a == c)    # True   (same value)
```

3. Custom classes
   
   If you define `__eq__`, then == uses your logic.
   If you don’t define it, == falls back to identity (is).
   
```python
   class Person:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return self.name == other.name

p1 = Person("Manish")
p2 = Person("Manish")
p3 = p1

print(p1 == p2)   # True  (because of __eq__)
print(p1 is p2)   # False
print(p1 is p3)   # True
```

Without `__eq__`:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

a = Point(1, 2)
b = Point(1, 2)
print(a == b)   # False (default = identity)
print(a is b)   # False
```

4. Built-in types
   
   Most built-in types already define proper value equality:
   
```python
print(10 == 10)           # True
print("abc" == "abc")     # True
print([1, 2] == [1, 2])   # True
print({"a": 1} == {"a": 1})  # True
```

5. Important differences from Java

| Aspect               | Java                  | Python                                       |
| -------------------- | --------------------- | -------------------------------------------- |
| Value equality       | Must call .equals()   | Just use `==`                                |
| Identity check       | Use `==`              | Use is                                       |
| Strings              | .equals() recommended | `==` is fine (and preferred)                 |
| Null / None          | `== null`             | is None (preferred)                          |
| Custom class default | `==` = reference      | `==` = reference (until you define `__eq__`) |

**Best practices in Python**

```python
# Prefer this for value comparison
if a == b:
    ...

# Prefer this for identity / None checks
if a is None:
    ...
if a is b:
    ...
```

#### Type Casting integer and floats from string

```python
num_1 = '100'
num_2 = '200'

print(num_1 + num_2)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
100200
```

as we can see above, `num_1` and `num_2` are actual strings, so Python concats them, there will be cases where we get the integer from text file which is a string, so we need to do some arithmetic operations

```python
num_1 = int('100')
num_2 = int('200')

print(num_1 + num_2)
```

```text
manishsharma@MacBook-Air python-beginners-lessons % python datatypes/integers_and_floats.py
300
```


