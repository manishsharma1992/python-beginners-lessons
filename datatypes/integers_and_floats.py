
divider = "=================================="
next_line_char = '\n'

print(divider + "Arithmetic Operators" + divider)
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
print(next_line_char)

print(divider + "Incremental Operations - Integer" + divider)
num = 1;
num += 1 # Incrementing the value of num by 1.
print("Incremented num:", num) 
print (next_line_char)

print(divider + "Incremental Operations - Multiplication" + divider)
num = 3
num *= 3 # Multiplication assignment operator multiplies the variable by a value and assigns the result back to the variable.
print("Multiplication Assignment (num *= 3):", num)
print (next_line_char)
print(next_line_char)

print(divider + "Integer and Float Functions" + divider)
num = -3
print("Absolute value of num:", abs(num)) # Absolute value returns the non-negative value of a number.

pi = 3.14159265359
print("Rounded value of pi:", round(pi)) # Rounding returns the nearest integer or specified decimal places.
print("Rounded value of pi to 2 decimal places:", round(pi, 2)) # Rounding returns the nearest integer or specified decimal places. 
print(next_line_char)

print(divider + "Comparison Operators" + divider)
equals = 3 == 2 # Equality operator checks if two values are equal.
not_equals = 3 != 2 # Inequality operator checks if two values are not equal.
greater_than = 3 > 2 # Greater than operator checks if the left value is greater than the right value.
less_than = 3 < 2 # Less than operator checks if the left value is less than the right value.
greater_than_or_equal = 3 >= 2 # Greater than or equal operator checks if the left value is greater than or equal to the right value.
less_than_or_equal = 3 <= 2 # Less than or equal operator checks if the left value is less than or equal to the right value.

print("Equals: 3 == 2 -->", equals)
print("Not Equals: 3 != 2 -->", not_equals)
print("Greater Than: 3 > 2 -->", greater_than)
print("Less Than: 3 < 2 -->", less_than)
print("Greater Than or Equal: 3 >= 2 -->", greater_than_or_equal)
print("Less Than or Equal: 3 <= 2 -->", less_than_or_equal)
print(next_line_char)



