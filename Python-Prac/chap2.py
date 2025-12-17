# Answers to the questions — written and demonstrated in Python.
# Run this file or read the comments + examples to see each concept.

# 1) Why are functions advantageous to have in your programs?
# ----------------------------------------------------------------
# - They let you **reuse** code (write once, call many times).
# - They help **organize** programs into smaller, understandable pieces.
# - They make code **easier to test** and **debug**.
# - They allow **abstraction**: hide implementation details behind a name.
# - They let you avoid repetition (DRY principle).
#
# Example:
def greet(name):
    """Reusable piece: prints a greeting for any name."""
    print("Hello,", name)

greet("Punit")
greet("Alice")

# 2) When does the code in a function execute: when the function is defined or when the function is called?
# ----------------------------------------------------------------
# - The body of a function **does not** run when the function is defined.
# - The body runs **only when the function is called**.
#
def side_effect_example():
    print("Function body is executing now!")

print("Defining the function above did not execute the body.")
print("Now calling it:")
side_effect_example()

# 3) What statement creates a function?
# ----------------------------------------------------------------
# - The `def` statement (or `lambda` for anonymous single-expression functions).
#
# Example:
def add(a, b):
    return a + b
# Lamda functions
n = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(n(5))   
print(n(-3))  
print(n(0))
# 4) What is the difference between a function and a function call?
# ----------------------------------------------------------------
# - A **function** is the object that contains code and a name (e.g., `add`).
# - A **function call** invokes the function and runs its code (e.g., `add(2, 3)`).
#
# Example:
print("Function object:", add)        # prints the function object
print("Function call result:", add(2, 3))

# 5) How many global scopes are there in a Python program? How many local scopes?
# ----------------------------------------------------------------
# - There is **one global scope per module**. In a simple script there is typically one global scope.
# - There is a **new local scope created for each function call** (each invocation has its own locals).
#
# Example demonstrating two calls create two separate local scopes:
def f_local(x):
    y = x + 1   # y is local to this function call
    print("Inside f_local:", x, y)
    return y

a = f_local(1)
b = f_local(10)
# The `y` for the first call and the second call do not interfere.

# 6) What happens to variables in a local scope when the function call returns?
# ----------------------------------------------------------------
# - Local variables are normally destroyed (their references are removed) when the function returns.
# - If nothing else references those objects, they become eligible for garbage collection.
# - Exception: closures (inner functions that capture locals) can keep values alive.
#
def make_adder(n):
    def adder(x):     # adder closes over n
        return x + n
    return adder

plus5 = make_adder(5)  # the value 5 survives inside the closure even after make_adder returns
print("plus5(10) ->", plus5(10))

# 7) What is a return value? Can a return value be part of an expression?
# ----------------------------------------------------------------
# - A **return value** is the object a function hands back to its caller via `return`.
# - Yes — a return value can be used in expressions, assigned to variables, or passed to other functions.
#
def times_two(x):
    return x * 2

result = times_two(7) + 3  # using the return value as part of an expression
print("times_two(7) + 3 ->", result)

# 8) If a function does not have a return statement, what is the return value of a call to that function?
# ----------------------------------------------------------------
# - It returns `None` implicitly.
#
def no_return():
    x = 5  # does not return anything explicitly

r = no_return()
print("Return of no_return() is:", r, "and its type is", type(r))

# 9) How can you force a variable in a function to refer to the global variable?
# ----------------------------------------------------------------
# - Use the `global` keyword inside the function to tell Python you mean the module-level name.
#
counter = 0

def increment_global():
    global counter      # declares that counter refers to the global variable
    counter += 1

print("counter before:", counter)
increment_global()
print("counter after:", counter)

# Note: using globals is sometimes necessary but often discouraged for clean design.
# Prefer returning values and passing state explicitly.

# 10) What is the data type of None?
# ----------------------------------------------------------------
# - The type of `None` is `NoneType`.
print("Type of None:", type(None))

# 11) What does the `import areallyourpetsnamederic` statement do?
# ----------------------------------------------------------------
# - Python will try to locate a module with the name `areallyourpetsnamederic`
#   and load it (execute it) into sys.modules.
# - If that module is not found, an `ImportError` (or `ModuleNotFoundError`) is raised.
#
# This is a literary/example module name used in tutorials; it does not exist by default.
# Example safe demonstration (commented because executing it will likely raise an error):
# import areallyourpetsnamederic  # this will raise ModuleNotFoundError unless the module exists

# 12) If you had a function named bacon() in a module named spam, how would you call it after importing spam?
# ----------------------------------------------------------------
# Option 1 - import module and call via module name:
# import spam
# spam.bacon()
#
# Option 2 - import the function directly:
# from spam import bacon
# bacon()
#
# Demonstration (we'll simulate module by creating a simple object):
class spam:
    @staticmethod
    def bacon():
        print("bacon from spam module")

spam.bacon()   # calling as spam.bacon()
# If `from spam import bacon` were used, you'd call `bacon()` directly.

# 13) How can you prevent a program from crashing when it gets an error?
# ----------------------------------------------------------------
# - Use `try` / `except` blocks to catch exceptions and handle them gracefully.
# - Optionally use `finally` for cleanup that must run whether or not an error occurred.
#
# Example:
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero — returning None instead.")
        return None

print("safe_divide(10, 2) ->", safe_divide(10, 2))
print("safe_divide(10, 0) ->", safe_divide(10, 0))

# 14) What goes in the try clause? What goes in the except clause?
# ----------------------------------------------------------------
# - **try**: put the code that might raise an exception (risky code).
# - **except**: put the code that handles the exception(s) — what to do if the risk occurs.
#
# Example showing structure and multiple except types:
try:
    value = int("not-a-number")   # risky: can raise ValueError
except ValueError as e:
    print("Caught ValueError:", e)
except Exception as e:
    print("Caught some other exception:", e)
else:
    # runs only if no exception occurred
    print("Conversion succeeded, value =", value)
finally:
    # runs no matter what (useful for cleanup)
    print("Finally block always runs.")

# --- End of answers --- #
