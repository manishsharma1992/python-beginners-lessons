## Indexing and Slicing

We have discussed this in length in strings chapter 

![[Strings#String length and indexing#Indexing#Why Python has it (design rationale)]]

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

![[Lists#Indexing and Slicing#Visual Representation]]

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

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[3:8]) # remember again here, end index is not inclusive
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[3, 4, 5, 6, 7]
```

##### Example #3: Extracting same set of elements 3 - 7, but mixing and matching positive and negative indexes

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-7:8])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[3, 4, 5, 6, 7]
```

##### Example #4: Extracting from certain index to the end of the list

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-9:])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

##### Example #5: `[:]` returns a copy of the list

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[:])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

#### Advance Slicing: How to use `step`

![[Lists#Indexing and Slicing#Slicing of a list#Parameter meanings]]
##### Example #1: Skipping a element between a range - negative index as a starting index

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[-8:9:2])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[2, 4, 6, 8]
```

##### Example #2: Skipping a element between a range - positive index as a starting index

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(my_list[2:-1:2])
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[2, 4, 6, 8]
```

##### Example #3: Reversing a list using step

![[Lists#Indexing and Slicing#Visual Representation]]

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

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(::-1)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

##### Example #5: Reversing a complete list with step `2`

![[Lists#Indexing and Slicing#Visual Representation]]

```python
my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(::-2)
```

```shell
(.venv) manishsharma@MacBook-Air beginners-lessons % python lists/lists.py  
[9, 7, 5, 3, 1]
```
