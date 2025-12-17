# Collatz Sequence Program
# For any positive integer n:
#   - If n is even → divide it by 2
#   - If n is odd  → multiply by 3 and add 1
# Repeat until the value becomes 1.

def collatz(number):
    if number % 2 == 0:
        result = number // 2
        return result
    else:
        result = 3 * number + 1
        return result
try:
    n = int(input("Enter an integer to start the Collatz sequence: "))

    while n != 1:
        n = collatz(n)

except ValueError:
    print("Error: Please enter a valid integer.")


# Comma Code 
# Takes a list and returns a string where items are separated by
# commas and spaces, with 'and' before the last item.

def comma_code(items):
    if len(items) == 0:
        return ''
    elif len(items) == 1:
        return str(items[0])
    else:
        return ', '.join(items[:-1]) + ', and ' + items[-1]
spam = ['apples', 'bananas', 'tofu', 'cats']
result = comma_code(spam)
print(result)

# CHARACTER PICTURE GRID
grid = [
    ['.', '.', '.', '.', '.', '.'],
    ['.', 'O', 'O', '.', '.', '.'],
    ['O', 'O', 'O', 'O', '.', '.'],
    ['O', 'O', 'O', 'O', 'O', '.'],
    ['.', 'O', 'O', 'O', 'O', 'O'],
    ['O', 'O', 'O', 'O', 'O', '.'],
    ['O', 'O', 'O', 'O', '.', '.'],
    ['.', 'O', 'O', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.']
]
for y in range(len(grid[0])):       #Calculating number of columns , that is 6
    for x in range(len(grid)):      #Calculating number of rows , that is 9
        print(grid[x][y], end='')   
    print()                        