# ==============================================================
# Python Worksheet: Boolean Logic, Comparisons, and Loops
# ==============================================================

# 1) What are the two values of the Boolean data type? How do you write them?
# --------------------------------------------------------------------------
# Boolean values: True and False (capitalized)

print("1) Boolean values are:", True, "and", False)

# 2) What are the three Boolean operators?
# ----------------------------------------
# and, or, not

print("2) Boolean operators are: and, or, not")

# 3) Truth tables for Boolean operators
# -------------------------------------

print("\n3) Truth tables:")
A_values = [False, True]
print("A\tB\tA and B\tA or B\tnot A")
for A in A_values:
    for B in A_values:
        print(A, "\t", B, "\t", A and B, "\t", A or B, "\t", not A)

# 4) Evaluate given expressions
# -----------------------------
print("\n4) Expression evaluations:")
print("(5 > 4) and (3 == 5) =", (5 > 4) and (3 == 5))
print("not (5 > 4) =", not (5 > 4))
print("(5 > 4) or (3 == 5) =", (5 > 4) or (3 == 5))
print("not ((5 > 4) or (3 == 5)) =", not ((5 > 4) or (3 == 5)))
print("(True and True) and (True == False) =", (True and True) and (True == False))
print("(not False) or (not True) =", (not False) or (not True))

# 5) What are the six comparison operators?
# -----------------------------------------
# ==, !=, >, <, >=, <=
print("\n5) Six comparison operators are: ==, !=, >, <, >=, <=")

# 6) Difference between equal-to and assignment operator
# ------------------------------------------------------
# '=' assigns, '==' compares
x = 10
print("\n6) '=' assigns values, '==' compares them")
print("x = 10 assigns 10 to x; (x == 10) returns", x == 10)

# 7) What is a condition?
# -----------------------
# A condition is an expression that returns True or False.
x = 7
print("\n7) Example condition: (x > 5) evaluates to", x > 5)

# 8) Identify the three blocks in this code
# -----------------------------------------
print("\n8) Example of nested blocks:")
spam = 0
if spam == 10:
    print('eggs')              # Block 1 (outer if)
    if spam > 5:
        print('bacon')         # Block 2 (inner if)
    else:
        print('ham')           # Block 3 (inner else)
    print('spam')              # Still inside outer if
print('spam')                  # Outside all blocks

# 9) Code to print Hello, Howdy, or Greetings!
# --------------------------------------------
print("\n9) Conditional output based on 'spam' value:")
spam = 2
if spam == 1:
    print("Hello")
elif spam == 2:
    print("Howdy")
else:
    print("Greetings!")

# 10) What to press in an infinite loop
# -------------------------------------
# Press Ctrl + C to stop the program.
print("\n10) Press Ctrl+C to interrupt an infinite loop.")

# 11) Difference between break and continue
# -----------------------------------------
print("\n11) break vs continue demonstration:")
for i in range(5):
    if i == 2:
        continue   # skips printing 2
    if i == 4:
        break      # stops loop entirely
    print("i =", i)
# Output will be 0, 1, 3

# 12) Difference between range(10), range(0,10), and range(0,10,1)
# ----------------------------------------------------------------
print("\n12) All three produce the same numbers:", list(range(10)))

# 13) Print numbers 1–10 using for and while loops
# -----------------------------------------------
print("\n13a) Using for loop:")
for i in range(1, 11):
    print(i, end=' ')
print()

print("13b) Using while loop:")
i = 1
while i <= 10:
    print(i, end=' ')
    i += 1
print()

# 14) Call bacon() function inside spam module
# --------------------------------------------
print("\n14) Example: calling bacon() function inside spam module")

# Example simulation (we’ll mock a spam module as a class)
class spam:
    @staticmethod
    def bacon():
        print("bacon() from spam module called!")

# Calling using module name
spam.bacon()

# Extra Credit: round() and abs() functions
# -----------------------------------------
print("\nExtra Credit: round() and abs() examples")
print("round(3.14159, 2) =", round(3.14159, 2))
print("round(2.5) =", round(2.5))
print("round(3.5) =", round(3.5))
print("abs(-5) =", abs(-5))
print("abs(-3.14) =", abs(-3.14))
print("abs(3 + 4j) =", abs(3 + 4j))

# ==============================================================
# END OF SCRIPT
# ==============================================================
