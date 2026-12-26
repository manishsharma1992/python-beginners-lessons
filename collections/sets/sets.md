# Sets

- Sets are unordered list which stores the unique values (removes duplicate values)
- Sets are represented by `{}` 

```python
courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}
print("Courses before add: ", courses)
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python collections/sets/sets.py  
Courses before add:  {'Computer Science', 'Economics', 'Music', 'Physical Education', 'Math', 'History'}
```

as we can see that, the order of insertion is not maintained and plus the duplicates `Coumputer Science` is removed from the output

## Sets built-in methods

### `intersection` - method returns a set that contains all items that are present in both sets

```python
courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}
machine_learning_courses = {'Machine Learning', 'Deep Learning', 'Natural Language Processing', 'Computer Vision', 'Math', 'Computer Science'}
print("Intersection of courses and machine_learning_courses: ", courses.intersection(machine_learning_courses))
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python collections/sets/sets.py  
Courses before add:  {'Computer Science', 'Economics', 'Music', 'Physical Education', 'Math', 'History'}
```

### `difference` - method returns a set that contains all items that are present in the first set but not in the second set

```python
courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}

machine_learning_courses = {'Machine Learning', 'Deep Learning', 'Natural Language Processing', 'Computer Vision', 'Math', 'Computer Science'}

print("Difference of courses and machine_learning_courses: ", courses.difference(machine_learning_courses))
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python collections/sets/sets.py
Difference of courses and machine_learning_courses:  {'Physical Education', 'Music', 'History', 'Economics'}
```

### `symmetric_difference` - method returns a set that contains all items that are present in either set but not in both sets

```python
courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}

machine_learning_courses = {'Machine Learning', 'Deep Learning', 'Natural Language Processing', 'Computer Vision', 'Math', 'Computer Science'}

print("Symmetric difference of courses and machine_learning_courses: ", courses.symmetric_difference(machine_learning_courses))
```

```text
(.venv) manishsharma@MacBook-Air python-beginners-lessons % python collections/sets/sets.py
Symmetric difference of courses and machine_learning_courses:  {'Natural Language Processing', 'History', 'Machine Learning', 'Deep Learning', 'Computer Vision', 'Economics', 'Music', 'Physical Education'}
```

### `union` - method returns a set that contains all items that are present in either set

```python
courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}

machine_learning_courses = {'Machine Learning', 'Deep Learning', 'Natural Language Processing', 'Computer Vision', 'Math', 'Computer Science'}

print("Union of courses and machine_learning_courses: ", courses.union(machine_learning_courses))
```

```text
Union of courses and machine_learning_courses:  {'Computer Vision', 'History', 'Music', 'Physical Education', 'Math', 'Economics', 'Deep Learning', 'Natural Language Processing', 'Machine Learning', 'Computer Science'}
```

