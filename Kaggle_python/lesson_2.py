## Tutorial

# Getting Help
help(round)
# Python will provide the description about round

# Defining functions
def least_difference(a, b, c):
    diff1 = abs(a - b)
    diff2 = abs(b - c)
    diff3 = abs(a - c)
    return min(diff1, diff2, diff3)

print(
    least_difference(1, 10, 100),
    least_difference(1, 10, 10),
    least_difference(5, 6, 7)
)
# 9 0 1

help(least_difference)
# Python can't provide description of my function so I can provide it in docstring

# Docstrings
def least_difference(a, b, c):
    """Return the smallest difference between any two numbers
    among a, b and c.
    
    >>> least_difference(1, 5, -5)
    4
    """
    diff1 = abs(a - b)
    diff2 = abs(b - c)
    diff3 = abs(a - c)
    return min(diff1, diff2, diff3)

# Default arguments
print(1, 2, 3, sep = ' < ')
# 1 < 2 < 3

print(1, 2, 3)
# 1 2 3

def greet(who = "Colin"):
    print("Hello,", who)

greet()
greet(who = "Kaggle")
greet("world")
# Hello, Colin
# Hello, Kaggle
# Hello, world

# Functions Applied to Functions
def mult_by_five(x):
    return 5 * x

def call(fn, arg):
    """Call fn on arg"""
    return fn(arg)

def squared_call(fn, arg):
    """Call fn on the result of calling fn on arg"""
    return fn(fn(arg))

print(
    call(mult_by_five, 1),
    squared_call(mult_by_five, 1),
    sep = '\n', # '\n' is the newline character - it starts a new line
)
# 5
# 25

def mod_5(x):
    """Return the remainder of x after dividing by 5"""
    return x % 5

print(
    'Which number is biggest?',
    max(100, 51, 14),
    'Which number is the biggest modulo 5?',
    max(100, 51, 14, key=mod_5),
    sep='\n',
)
# Which number is biggest?
# 100
# Which number is the biggest modulo 5?
# 14

## Exercise

# 1
def round_to_two_places(num):
    """Return the given number rounded to two decimal places. 
    
    >>> round_to_two_places(3.14159)
    3.14
    """
    return round(num, 2)
    # ("pass" is a keyword that does literally nothing. We used it as a placeholder
    # because after we begin a code block, Python requires at least one line of code)
    pass

# 2
round(3156, -2)
# 3200

# ndigits = -1 -> rounds to the nearest 10, ndigits = -2 rounds to the nearest 100
# 338,424 -> round() with ndigits = -3 -> 338,000
# 2,166,086 -> round() with ndigits = -3 -> 2,166,000

# 3
# In the previous exercise, the candy-sharing friends Alice, Bob and Carol tried to split candies evenly. For the sake of their friendship, any candies left over would be smashed
# Modify it so that it optionally takes a second argument representing the number of friends the candies are being split between. If no second argument is provided, it should assume 3 friends, as before
def to_smash(total_candies, n_friends = 3):
    return total_candies % n_friends