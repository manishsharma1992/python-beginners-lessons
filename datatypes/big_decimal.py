from decimal import Decimal, getcontext

# Java BigDecimal equivalent in Python is Decimal class from decimal module. It provides support for fast correctly-rounded decimal floating point arithmetic.

a = Decimal('0.1')
b = Decimal('0.2')
print("Decimal Addition:", a + b) # Decimal addition returns the sum of two decimal numbers.

getcontext().prec = 28 # Setting the precision for Decimal operations.
print(Decimal('1.1') / Decimal('3')) # Decimal division returns a decimal result with specified precision.
