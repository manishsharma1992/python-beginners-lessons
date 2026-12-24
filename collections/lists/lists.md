
Lists and Tuples allow us to work with sequential data, and Sets allow us to work with unordered unique values.

---
# List
## Modifying list content

### `append` method

Append object to the end of the list.

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before append: ", courses)
courses.append("Computer Science")
print("Courses after append: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before append:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses after append:  ['Math', 'Science', 'History', 'Art', 'Music', 'Computer Science']
```

### `insert` method

method adds an element at a specific index in the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before insert: ", courses)
courses.insert(2, "Physical Education")
print("Courses after insert: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before insert:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses after insert:  ['Math', 'Science', 'Physical Education', 'History', 'Art', 'Music']
```

### `extend` method

method adds multiple elements to the end of the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before extend: ", courses)
courses.extend(["Computer Science", "Economics"])
print("Courses after extend: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before extend:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses after extend:  ['Math', 'Science', 'History', 'Art', 'Music', 'Computer Science', 'Economics']
```

### `remove` method

method removes the first occurrence of a specified element from the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before remove: ", courses)
courses.remove("Art")
print("Courses after remove: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py 
Courses before remove:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses after remove:  ['Math', 'Science', 'History', 'Music']
```

### `pop` method

method removes the element at a specific index from the list and returns a list element, if we give no index in its arguments then, `pop` method by-default removes the last element in the `list`

```python
courses = ["Math", "Science", "History", "Art", "Music"]
removed_courses = courses.pop()
print("Removed courses: ", removed_courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Removed courses:  Music
```

if we give an index as an argument in the `pop` method then it removes an element from that particular index

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before pop: ", courses)
removed_course = courses.pop(1)
print("Removed course: ", removed_course)
print("Courses after pop: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before pop:  ['Math', 'Science', 'History', 'Art', 'Music']
Removed course:  Science
Courses after pop:  ['Math', 'History', 'Art', 'Music']
```

---
## Sorting and built-in methods

### `reverse` method

method reverses the order of elements in the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before reverse: ", courses)
courses.reverse()
print("Courses after reverse: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before reverse:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses after reverse:  ['Music', 'Art', 'History', 'Science', 'Math']
```

### `sort` method

method sorts the elements of the list in ascending order, this method sorts on the original instance of the object.

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before sort: ", courses)
courses.sort()
print("Courses after sort: ", courses)
```

method with `reverse=True` sorts the elements of the list in descending order

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before sort: ", courses)
courses.sort(reverse=True)
print("Courses after sort: ", courses)
```

### `sorted` built-in function

**Difference between `list.sort()` and `sorted` function**

| Feature            | list.sort()            | sorted()                                 |
| ------------------ | ---------------------- | ---------------------------------------- |
| Type               | List method            | Built-in function                        |
| Modifies original? | Yes (in-place)         | No                                       |
| Returns            | None                   | A new sorted list                        |
| Works on           | Only lists             | Any iterable (list, tuple, string, etc.) |
| Extra memory       | Almost none (in-place) | Creates a new list                       |
`sorted()` does **not** create a deep copy.

It creates a **new list** that contains references to the **same objects** that were in the original iterable (a shallow copy of the sequence), then sorts that new list.

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses before sorted: ", courses)
sorted_courses = sorted(courses)
print("Sorted courses: ", sorted_courses)
print("Courses after sorted: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses before sorted:  ['Math', 'Science', 'History', 'Art', 'Music']
Sorted courses:  ['Art', 'History', 'Math', 'Music', 'Science']
Courses after sorted:  ['Math', 'Science', 'History', 'Art', 'Music']
```

**Where sorted() is used most**

1. You don’t want to modify the original
   
```python
data = [3, 1, 4, 2]
sorted_data = sorted(data)   # data remains [3, 1, 4, 2]
```

2. The input is not a list
   
```python
sorted("cba")           # ['a', 'b', 'c']
sorted((3, 1, 2))       # [1, 2, 3]
sorted({5, 1, 3})       # [1, 3, 5]
```

3. You need a sorted version for further processing without side effects
   
```python
for item in sorted(items, key=lambda x: x.score, reverse=True):
    ...
```

4. Functional / immutable style — when you prefer not to mutate data.

**When to use which**

| Situation                            | Prefer      |
| ------------------------------------ | ----------- |
| You own the list and want it sorted  | list.sort() |
| You must keep the original unchanged | sorted()    |
| Input is not a list                  | sorted()    |
| Memory is extremely tight            | list.sort() |
| You want a sorted copy               | sorted()    |

### `min` , `max` and `sum` method of list

`min()` and `max()` work on any comparable values. `sum()` is mainly for numbers.

1. `min` and `max`
   
   They work on any iterable whose elements can be compared with < / >.
   
   - **Numbers**

```python
nums = [7, 8, 3, 2, 9, 1, 5]
print("Numbers: ", nums)
print("Minimum number: ", min(nums))
print("Maximum number: ", max(nums))
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Numbers:  [7, 8, 3, 2, 9, 1, 5]
Minimum number:  1
Maximum number:  9
```

 - Strings (lexicographical / dictionary order)
   
```python
words = ["apple", "banana", "cherry", "date"]
print(min(words))   # 'apple'
print(max(words))   # 'date'

print(min("python"))   # 'h'
print(max("python"))   # 'y'
```

- With a key function (very common in real code)

```python
person = [
    { "first_name": "John", "last_name": "Doe", "age": 30 },
    { "first_name": "Jane", "last_name": "Smith", "age": 25 },
    { "first_name": "Alice", "last_name": "Johnson", "age": 35 }
]

youngest = min(person, key=lambda x: x["age"])
oldest = max(person, key=lambda x: x["age"])

print(divider, "Min and Max Methods with Dictionaries", divider)
print("Youngest person: ", f"{str(youngest["last_name"]).upper()}, {youngest["first_name"]}")
print("Oldest person: ", f"{str(oldest["first_name"]).upper()}, {oldest["last_name"]}")
print(new_line_char)
```

```text
=============== Min and Max Methods with Dictionaries ====================
Youngest person:  SMITH, Jane
Oldest person:  ALICE, Johnson
```

2. `sum` 
   
   `sum()` is designed for numbers. It does not work on strings.

```python
print(sum([1, 2, 3, 4]))        # 10
print(sum([1.5, 2.5, 3.0]))     # 7.0

# This fails
# sum(["a", "b", "c"])          # TypeError
```

For strings you use `''.join()` instead:

```python
print(''.join(["a", "b", "c"]))   # 'abc'
```

#### Real-world examples

##### Finding extremes in data

```python
temperatures = [22.5, 19.0, 31.2, 28.4, 15.7]
print("Coldest:", min(temperatures))
print("Hottest:", max(temperatures))
print("Average:", sum(temperatures) / len(temperatures))
```

##### Shortest / longest string

```python
usernames = ["alice", "bob", "christopher", "dan"]
shortest = min(usernames, key=len)
longest  = max(usernames, key=len)
print(shortest, longest)   # bob christopher
```

##### Highest scoring student

```python
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
top_student = max(scores, key=scores.get)
print(top_student, scores[top_student])   # Bob 92
```

##### Total cost / revenue

```python
prices = [19.99, 4.50, 12.00, 8.75]
total = sum(prices)
print(f"Total: ${total:.2f}")
```

##### Earliest / latest date (as strings in ISO format)

```python
dates = ["2026-03-15", "2026-01-10", "2026-12-01"]
print(min(dates))   # 2026-01-10
print(max(dates))   # 2026-12-01
```

### Summary

| Function | Works on numbers | Works on strings            | Typical use                                            |
| -------- | ---------------- | --------------------------- | ------------------------------------------------------ |
| min()    | Yes              | Yes (lex order or with key) | Smallest value, shortest string, youngest person, etc. |
| max()    | Yes              | Yes (lex order or with key) | Largest value, longest string, highest score, etc.     |
| sum()    | Yes              | No                          | Totals, averages, aggregations of numbers              |

---
## Searching and looping lists

### `index` method

method returns the index of the first occurrence of a specified element in the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses: ", courses)
index_of_science = courses.index("Science")
print("Index of 'Science': ", index_of_science)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses:  ['Math', 'Science', 'History', 'Art', 'Music']
Index of 'Science':  1
```


### `in` operator

operator checks if an element exists in the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses: ", courses)
is_math_in_courses = "Math" in courses
print("Is 'Math' in courses? ", is_math_in_courses)
```

### `not in` operator

operator checks if an element does not exist in the list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses: ", courses)
is_physics_not_in_courses = "Physics" not in courses
print("Is 'Physics' not in courses? ", is_physics_not_in_courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses:  ['Math', 'Science', 'History', 'Art', 'Music']
Is 'Physics' not in courses?  True
```

### `for-loop` looping a list

```python
courses = ["Math", "Science", "History", "Art", "Music"]
print("Courses: ", courses)
print("Iterating over courses:")
for course in courses:
	print(course)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python lists/lists.py
Courses:  ['Math', 'Science', 'History', 'Art', 'Music']
Iterating over courses:
Math
Science
History
Art
Music
```

most of the times we want index and value both, so above example resembles `for-each` loop in `Java` , in `Python` if we want both index and the value we will use `enumerate` built-in function

```python
courses = ['Math', 'Science', 'History', 'Art', 'Music']
print(divider, "For Loop - With Index", divider)
print("Courses: ", courses)
print("Iterating over courses with index: ")
for index, course in enumerate(courses):
	print(f"Index: {index}, Course: {course}")
```

```text
=========================== For Loop - With Index ===========================
Courses:  ['Math', 'Science', 'History', 'Art', 'Music']
Iterating over courses with index:
Index: 0, Course: Math
Index: 1, Course: Science
Index: 2, Course: History
Index: 3, Course: Art
Index: 4, Course: Music
```

we can also have customised index too in our `enumerate` built-in function 

```python
courses = ['Math', 'Science', 'History', 'Art', 'Music']
print(divider, "For Loop - With Customized index", divider)
print("Courses : ", courses)
print("Iterating over courses with customized index:")
for index, course in enumerate(courses, start=1):
	print(f"Index: {index}, Course: {course}")
```

```text
=========================== For Loop - With Customized index ===========================
Courses :  ['Math', 'Science', 'History', 'Art', 'Music']
Iterating over courses with customized index:
Index: 1, Course: Math
Index: 2, Course: Science
Index: 3, Course: History
Index: 4, Course: Art
Index: 5, Course: Music
```

we can convert list to string using `join` built-in function of `str`

```python
courses = ['Math', 'Science', 'History', 'Art', 'Music']
print("Courses: ", courses)
courses_str = ' | '.join(courses)
print("Courses as string: ", courses_str)
```

```text
Courses:  ['Math', 'Science', 'History', 'Art', 'Music']
Courses as string:  Math | Science | History | Art | **Music**
```

if we want to convert the same string back to list again we can use `split` built-in function of `str`

```python
print(divider, "Split Method", divider)
print("Courses string: ", courses_str)
courses_list = courses_str.split(' | ')
print("Courses as list: ", courses_list)
```

```text
Courses string:  Math | Science | History | Art | Music
Courses as list:  ['Math', 'Science', 'History', 'Art', 'Music']
```


---
## Indexing and Slicing

We have discussed this in length in strings chapter, lookup in string package. 

In python, indexes can also start from negative indexes, below is the visual representation of the list

### Visual Representation

| 0    | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0    | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   |
| \-10 | \-9 | \-8 | \-7 | \-6 | \-5 | \-4 | \-3 | \-2 | \-1 |
### Working with positive and negative indexes

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py   
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

working with positive index

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[5])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
5
```

working with negative index

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-5])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
5
```

### Slicing of a list

When we have to extract a range of elements from a list, we use below syntax
`list[start:end:step]`

#### Parameter meanings

| Parameter | Meaning                   | Default (step > 0) | Default (step < 0)                                       |
| --------- | ------------------------- | ------------------ | -------------------------------------------------------- |
| start     | Inclusive start index     | 0                  | len(sequence) - 1 (i.e. last element)                    |
| end       | Exclusive end index       | len(sequence)      | before the first element (effectively -len-1 or similar) |
| step      | Increment between indices | 1                  | —                                                        |

#### Basic Slicing
##### Example #1: First 5 elements 

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# now as we know that end index is exclusive, so the output we are expecting
# is [0, 1, 2, 3, 4, 5]
print(my_list[0:5]) # [0, 1, 2, 3, 4]
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[0, 1, 2, 3, 4]
```

##### Example #2: Elements from 3 - 7

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[3:8]) # remember again here, end index is not inclusive
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[3, 4, 5, 6, 7]
```

##### Example #3: Extracting same set of elements 3 - 7, but mixing and matching positive and negative indexes

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-7:8])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[3, 4, 5, 6, 7]
```

##### Example #4: Extracting from certain index to the end of the list

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-9:])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

##### Example #5: `[:]` returns a copy of the list

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[:])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

#### Advance Slicing: How to use `step`

![[#Parameter meanings]]
##### Example #1: Skipping a element between a range - negative index as a starting index

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-8:9:2])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[2, 4, 6, 8]
```

##### Example #2: Skipping a element between a range - positive index as a starting index

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[2:-1:2])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[2, 4, 6, 8]
```

##### Example #3: Reversing a list using step

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[2:-1:-1])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[]
```

now if we see that the output is returned as empty list, the reason why its a empty list is because, if we break down `print(my_list[2:-1:-1])` 
`my_list[2] = 2` 
`my_list[-1] = 9`, 
but as we know `[2:-1]` `-1` is not inclusive so we reaching only till `my_list[-2] = 8`, now talking about the step `-1`, python does not know how to get to `my_list[-2]` with step `-1`, hence it prints empty list `[]`

**Correct Way**

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(-2:2:-1)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[8, 7, 6, 5, 4, 3]
```

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(6:-10:-1)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[6, 5, 4, 3, 2, 1]
```

##### Example #4: Reversing a complete list

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(::-1)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

##### Example #5: Reversing a complete list with step `2`

![[#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(::-2)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[9, 7, 5, 3, 1]
```

---
