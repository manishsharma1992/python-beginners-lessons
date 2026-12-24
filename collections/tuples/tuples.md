# Tuples
`tuples` are immutable list, meaning the after the list is created we cannot modify it.

| Term      | Meaning                                          |
| --------- | ------------------------------------------------ |
| Mutable   | The object can be changed after it is created    |
| Immutable | The object cannot be changed after it is created |

**List (mutable)**

```python
nums = [1, 2, 3]
nums.append(4)          # modifies the same list
nums[0] = 99            # modifies the same list
print(nums)             # [99, 2, 3, 4]
```

The list object is modified in place. The variable `nums` still points to the same object.

**Tuples (immutable)**

```python
coords = (1, 2, 3)
# coords[0] = 99        # TypeError: 'tuple' object does not support item assignment
# coords.append(4)      # AttributeError

# You can only create a new tuple
new_coords = coords + (4,)
print(new_coords)       # (1, 2, 3, 4)
print(coords)           # (1, 2, 3)   original unchanged
```

Once a tuple is created, its contents cannot be altered.

**Other common examples**

| Mutable                     | Immutable        |
| --------------------------- | ---------------- |
| list                        | tuple            |
| dict                        | str              |
| set                         | int, float, bool |
| custom objects (by default) | frozenset        |
**Comparison with Java**

| Concept                         | Python                                                            | Java                                                                            |
| ------------------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| Immutable objects               | Built-in types like `tuple`, `str`, `int` are immutable by design | `String` is immutable; most other objects are mutable unless carefully designed |
| Keyword to prevent reassignment | None needed (variables are just names)                            | `final`                                                                         |
| What final does                 | —                                                                 | Prevents reassigning the reference. It does not make the object immutable       |
| True immutability               | Property of the type                                              | Must be designed: private final fields + no setters + defensive copies          |
**Practical Difference**

| Aspect                    | Python                                                     | Java                                                                                   |
| ------------------------- | ---------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Hashable keys in dict/set | Only immutable types (or types that define proper hashing) | Objects must correctly implement hashCode() + equals(); mutable keys are dangerous     |
| Thread safety             | Immutable objects are inherently safer to share            | Same idea, but you must design for it                                                  |
| Default collections       | list is mutable, tuple is the immutable alternative        | ArrayList is mutable; use List.of() or Collections.unmodifiableList() for immutability |
| Strings                   | Immutable                                                  | Immutable                                                                              |
**Summary**

- In **Python**, mutability is a property of the type. Lists can be changed; `tuples` cannot.
- In **Java**, `final` only prevents reassignment of a variable. It does not make an object immutable. True immutability requires careful class design.
- Python makes the distinction simpler for everyday types (`list` vs `tuple`, `str` is always immutable), while Java requires more explicit effort to achieve the same guarantees.