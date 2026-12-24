nums = [7, 8, 3, 2, 9, 1, 5]
courses = ["Math", "Science", "History", "Art", "Music"]
divider = "==========================="
new_line_char = '\n'

# `append` method adds an element to the end of the list
print(divider, "Append Method", divider)
print("Courses before append: ", courses)
courses.append("Computer Science")
print("Courses after append: ", courses)
print(new_line_char)

# `insert` method adds an element at a specific index in the list
print(divider, "Insert Method", divider)
print("Courses before insert: ", courses)
courses.insert(2, "Physical Education")
print("Courses after insert: ", courses)
print(new_line_char)

# `extend` method adds multiple elements to the end of the list
print(divider, "Extend Method", divider)
print("Courses before extend: ", courses)
courses.extend(["Computer Science", "Economics"])
print("Courses after extend: ", courses)
print(new_line_char)

# `remove` method removes the first occurrence of a specified element from the list
print(divider, "Remove Method", divider)
print("Courses before remove: ", courses)
courses.remove("Art")
print("Courses after remove: ", courses)
print(new_line_char)

# `pop` method removes the element at a specific index from the list
print(divider, "Pop Method", divider)
print("Courses before pop: ", courses)
removed_course = courses.pop(1)
print("Removed course: ", removed_course)
print("Courses after pop: ", courses)
print(new_line_char) 

# `reverse` method reverses the order of elements in the list
print(divider, "Reverse Method", divider)
print("Courses before reverse: ", courses)
courses.reverse()
print("Courses after reverse: ", courses)
print(new_line_char)

# `sort` method sorts the elements of the list in ascending order
print(divider, "Sort Method - Ascending", divider)
print("Courses before sort: ", courses)
courses.sort()
print("Courses after sort: ", courses)
print(new_line_char)

# `sort` method with `reverse=True` sorts the elements of the list in descending order
print(divider, "Sort Method - Descending", divider)
print("Courses before sort: ", courses)
courses.sort(reverse=True)
print("Courses after sort: ", courses)
print(new_line_char)

# `sorted` function returns a new sorted list without modifying the original list
print(divider, "Sorted Function", divider)
print("Courses before sorted: ", courses)
sorted_courses = sorted(courses)
print("Sorted courses: ", sorted_courses)
print("Courses after sorted: ", courses)
print(new_line_char)

# `min`, `max` and `sum` methods of list
print(divider, "Min, Max and Sum Methods", divider)
print("Numbers: ", nums)
print("Minimum number: ", min(nums))
print("Maximum number: ", max(nums))
print("Sum of numbers: ", sum(nums))
print(new_line_char)

words = ["apple", "banana", "cherry", "date"]
print(divider, "Min and Max Methods with Strings", divider)
print("Words: ", words)
print("Minimum word: ", min(words)) # Lexicographically smallest
print("Maximum word: ", max(words)) # Lexicographically largest
print(new_line_char)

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

# `index` method returns the index of the first occurrence of a specified element in the list
print(divider, "Index Method", divider)
print("Courses: ", courses)
index_of_science = courses.index("Math")
print("Index of 'Math': ", index_of_science)
print(new_line_char)

# `in` operator checks if an element exists in the list
print(divider, "In Operator", divider)
print("Courses: ", courses)
is_math_in_courses = "Math" in courses
print("Is 'Math' in courses? ", is_math_in_courses)
print(new_line_char)

# `not in` operator checks if an element does not exist in the list
print(divider, "Not In Operator", divider)
print("Courses: ", courses)
is_physics_not_in_courses = "Physics" not in courses
print("Is 'Physics' not in courses? ", is_physics_not_in_courses)
print(new_line_char)

# `for` loop iterates over the elements of the list
print(divider, "For Loop", divider)
print("Courses: ", courses)
print("Iterating over courses:")
courses_list_str = ''
for course in courses:
    print(course)

courses = ['Math', 'Science', 'History', 'Art', 'Music']
# `for` loop with index 
print(divider, "For Loop - With Index", divider)
print("Courses: ", courses)
print("Iterating over courses with index: ", new_line_char)
for index, course in enumerate(courses):
    print(f"Index: {index}, Course: {course}")

# `for` loop with customized index
print(divider, "For Loop - With Customized index", divider)
print("Courses : ", courses)
print("Iterating over courses with customized index:")
for index, course in enumerate(courses, start=1):
    print(f"Index: {index}, Course: {course}")

# `join` method concatenates the elements of the list into a single string with a specified separator
print(divider, "Join Method", divider)
print("Courses: ", courses)
courses_str = ' | '.join(courses)
print("Courses as string: ", courses_str)

# `split` method splits a string into a list of substrings based on a specified separator
print(divider, "Split Method", divider)
print("Courses string: ", courses_str)
courses_list = courses_str.split(' | ') 
print("Courses as list: ", courses_list)