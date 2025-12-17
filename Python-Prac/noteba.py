# # change this code
# mystring = None
# myfloat = None
# myint = None

# # testing code
# if mystring == "hello":
#     print("String: %s" % mystring)
# if isinstance(myfloat, float) and myfloat == 10.0:
#     print("Float: %f" % myfloat)
# if isinstance(myint, int) and myint == 20:
#     print("Integer: %d" % myint)
# spam = int(input("Enter a number(1/2/any): "))

# if spam == 1:
#     print("Hello")
# elif spam == 2:
#     print("Howdy")
# else:
#     print("Greetings!")
# import the module and call with module prefix:
# import spam
# spam.bacon()
# import the function directly and call:
# from spam import bacon
# bacon()
# Rounds number to ndigits decimal places. If ndigits omitted, rounds to nearest integer. 
# Note: Python’s rounding uses “bankers rounding” (ties go to the nearest even number).
# round(3.14159)       3
# round(3.14159, 2)   3.14
# round(2.5)           2
# round(3.5)           4
# abs(x) : It returns the absolute value or indeed the distance from the origin in case of complex numbers or else the distance from zero:
# abs(3+4j)            5 which is indeed (√((3)^2+(4)^2) = Modulus)
# abs(-5)              5
# A parameter is a variable that an argument is stored in when a function is called. 
# Behind the scenes, Python adds return None to the end of any function definition with no return statement
# Code in the global scope cannot use any local variables.
# However, a local scope can access global variables.
# Code in a function’s local scope cannot use variables in any other local scope.
# You can use the same name for different variables if they are in different scopes. 
# That is, there can be a local variable named spam and a global variable also named spam.
def spam():
    eggs = 99
    bacon()
    print(eggs)
def bacon():
    ham = 101
    eggs = 0
spam()
# def spam():
#     eggs = 'spam local'
#     print(eggs) # prints 'spam local'
# def bacon():
#     eggs = 'bacon local'
#     print(eggs) # prints 'bacon local'
#     spam()
#     print(eggs) # prints 'bacon local'
# eggs = 'global'
# bacon()
# print(eggs)     # prints 'global'
def spam():
    global eggs
    eggs = 'spam'
eggs = 'global'
spam()
print(eggs)
# There are four rules to tell whether a variable is in a local scope or global scope:
# 1.If a variable is being used in the global scope (that is, outside of all functions), then it is always a global variable.
# 2.If there is a global statement for that variable in a function, it is a global variable.
# 3.Otherwise, if the variable is used in an assignment statement in the function, it is a local variable.
# 4.But if the variable is not used in an assignment statement, it is a global variable.

# def spam(divideBy):
#     try:
#         return 42 / divideBy
#     except ZeroDivisionError:
#        print('Error: Invalid argument.')
# print(spam(2))
# print(spam(12))
# print(spam(0))
# print(spam(1))


# def spam(divideBy):
#     return 42 / divideBy
# try:
#     print(spam(2))
#     print(spam(12))
#     print(spam(0))
#     print(spam(1))
# except ZeroDivisionError:         after the 90th statement the code exits out of the try and print the except portion
# print('Error: Invalid argument.')
# This is a guess the number game.
import random
secretNumber = random.randint(1, 20)
print('I am thinking of a number between 1 and 20.')
# Ask the player to guess 6 times.
for guessesTaken in range(1, 7):
    print(f'Take a guess,attempts left:{7-guessesTaken}')
    guess = int(input())
    if guess < secretNumber:
        print('Your guess is too low.')
    elif guess > secretNumber:
        print('Your guess is too high.')
    else:
        break   # This condition is the correct guess!
if guess == secretNumber:
    print('Good job! You guessed my number in ' + str(guessesTaken) + ' guesses!')
else:
    print('Nope. The number I was thinking of was ' + str(secretNumber))