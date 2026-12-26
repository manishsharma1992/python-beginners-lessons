courses = {'Physical Education', 'Music', 'Math', 'History', 'Economics', 'Computer Science', 'Computer Science'}
machine_learning_courses = {'Machine Learning', 'Deep Learning', 'Natural Language Processing', 'Computer Vision', 'Math', 'Computer Science'}
# print("Courses before add: ", courses)

# `intersection` method returns a set that contains all items that are present in both sets
print("Intersection of courses and machine_learning_courses: ", courses.intersection(machine_learning_courses))

# `difference` method returns a set that contains all items that are present in the first set but not in the second set
print("Difference of courses and machine_learning_courses: ", courses.difference(machine_learning_courses))

# `symmetric_difference` method returns a set that contains all items that are present in either set but not in both sets
print("Symmetric difference of courses and machine_learning_courses: ", courses.symmetric_difference(machine_learning_courses))

# `union` method returns a set that contains all items that are present in either set
print("Union of courses and machine_learning_courses: ", courses.union(machine_learning_courses))