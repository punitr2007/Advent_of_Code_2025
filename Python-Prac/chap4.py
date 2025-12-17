catNames = []
while True:
    print('Enter the name of cat ' + str(len(catNames) + 1) +
    ' (Or enter nothing to stop.):')
    name = input()
    if name == '':
        break
    catNames = catNames + [name] # list concatenation
print('The cat names are:')
for name in catNames:
    print(' ' + name)
spam = ['cat', 'dog', 'bat']
spam.insert(1, 'chicken')       # ['cat', 'chicken', 'dog', 'bat']
import random
messages = ['It is certain',
    'It is decidedly so',
    'Yes definitely',
    'Reply hazy try again',
    'Ask again later',
    'Concentrate and ask again',
    'My reply is no',
    'Outlook not so good',
    'Very doubtful']
print(messages[random.randint(0, len(messages) - 1)])
# type(('hello',))  <class 'tuple'>
# type(('hello'))   <class 'str'>




# ==============================================================
# Python Worksheet: Lists and Tuples
# ==============================================================

# 1) What is [] ?
# ----------------
# An empty list. It can store any number of elements.
empty_list = []
print("1) [] represents an empty list:", empty_list)

# 2) Assign 'hello' as the third value in spam = [2, 4, 6, 8, 10]
# ---------------------------------------------------------------
spam = [2, 4, 6, 8, 10]
spam[2] = 'hello'  # index 2 is the 3rd element (0-based index)
print("\n2) spam after replacing third value with 'hello':", spam)

# For the next few questions, assume:
spam = ['a', 'b', 'c', 'd']

# 3) What does spam[int('3' * 2) / 11] evaluate to?
# -------------------------------------------------
# '3' * 2 → '33'; int('33') = 33; 33 / 11 = 3.0
# spam[3] = 'd'
print("\n3) spam[int('3' * 2) / 11] =", spam[int('3' * 2) // 11])  # using // for integer index safety

# 4) What does spam[-1] evaluate to?
# ----------------------------------
# Negative indices count from the end. spam[-1] = 'd'
print("4) spam[-1] =", spam[-1])

# 5) What does spam[:2] evaluate to?
# ----------------------------------
# Slice up to index 2 (not including 2)
print("5) spam[:2] =", spam[:2])  # ['a', 'b']

# For the next few questions:
bacon = [3.14, 'cat', 11, 'cat', True]

# 6) What does bacon.index('cat') evaluate to?
# --------------------------------------------
# Returns the index of the first occurrence of 'cat'
print("\n6) bacon.index('cat') =", bacon.index('cat'))

# 7) What does bacon.append(99) do?
# ---------------------------------
bacon.append(99)
print("7) bacon after append(99):", bacon)

# 8) What does bacon.remove('cat') do?
# ------------------------------------
# Removes first occurrence of 'cat'
bacon.remove('cat')
print("8) bacon after remove('cat'):", bacon)

# 9) What are the operators for list concatenation and replication?
# -----------------------------------------------------------------
# Concatenation → +
# Replication → *
list1 = [1, 2]
list2 = [3, 4]
print("\n9) Concatenation:", list1 + list2)
print("   Replication:", list1 * 3)

# 10) Difference between append() and insert()
# ---------------------------------------------
# append() adds at the end.
# insert(index, value) adds at a specific position.
lst = ['x', 'y']
lst.append('z')
print("\n10) After append('z'):", lst)
lst.insert(1, 'inserted')
print("    After insert(1, 'inserted'):", lst)

# 11) Two ways to remove values from a list
# -----------------------------------------
# 1. remove(value)
# 2. del list[index] or pop(index)
numbers = [10, 20, 30, 40]
numbers.remove(20)
print("\n11) After remove(20):", numbers)
del numbers[1]
print("    After del numbers[1]:", numbers)

# 12) Similarities between lists and strings
# ------------------------------------------
# Both are sequences → can be indexed, sliced, looped over, and have length.
print("\n12) Similarities between lists and strings:")
print("- Both are iterable and indexable.")
print("- Both support slicing.")
print("- len() works on both.")
print("- Both can be concatenated using + and replicated using *.")

# 13) Difference between lists and tuples
# ---------------------------------------
# Lists are mutable (changeable); tuples are immutable (fixed).
my_list = [1, 2, 3]
my_tuple = (1, 2, 3)
print("\n13) list is mutable, tuple is immutable.")
my_list[0] = 100
print("    Modified list:", my_list)
print("    Tuple cannot be changed:", my_tuple)

# 14) Tuple containing only integer 42
# ------------------------------------
# Must include a trailing comma for single-item tuple.
single_tuple = (42,)
print("\n14) Single-item tuple:", single_tuple, "Type:", type(single_tuple))

# 15) Convert between lists and tuples
# ------------------------------------
l = [1, 2, 3]
t = (4, 5, 6)
print("\n15) Tuple form of list:", tuple(l))
print("    List form of tuple:", list(t))

# 16) What do variables that “contain” list values actually contain?
# ------------------------------------------------------------------
# They contain a reference (a pointer) to the list object in memory, not the list data itself.
a = [1, 2, 3]
b = a  # b refers to the same list object as a
a.append(4)
print("\n16) Variables contain references, not the list data itself.")
print("    a:", a)
print("    b (same object as a):", b)

# 17) Difference between copy.copy() and copy.deepcopy()
# -------------------------------------------------------
# copy.copy() → creates a shallow copy (outer list copied, inner objects referenced)
# copy.deepcopy() → creates a deep copy (entire structure recursively copied)

import copy

original = [[1, 2, 3], [4, 5, 6]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 'X'  # modify inner list
print("\n17) Shallow vs Deep Copy Example:")
print("    Original:", original)
print("    Shallow Copy:", shallow)  # inner lists affected
print("    Deep Copy:", deep)        # independent copy


