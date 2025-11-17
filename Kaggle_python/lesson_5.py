## Tutorial

# Loops
planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
for planet in planets:
    print(planet, end = ' ') # print all on same line
# Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune 

multiplicands = (2, 2, 2, 3, 3, 5)
product = 1
for mult in multiplicands:
    product = product * mult
product
# 360

s = 'steganograpHy is the practicE of conceaLing a file, message, image, or video within another fiLe, message, image, Or video.'
msg = ''
# print all the uppercase letters in s, one at a time
for char in s:
    if char.isupper():
        print(char, end = '')
# HELLO

# range()
for i in range (3):
    print("Doing important work. i =", i)
# Doing important work. i = 0
# Doing important work. i = 1
# Doing important work. i = 2

# while loops
i = 0
while i < 10:
    print(i, end = ' ')
    i += 1 # increase the value of i by 1
# 0 1 2 3 4 5 6 7 8 9 

# List comprehensions
squares = [n**2 for n in range (5)]
squares
# [0, 1, 4, 9, 16]

squares = []
for n in range(5):
    squares.append(n**2)
squares
# [0, 1, 4, 9, 16]

short_planets = [planet for planet in planets if len(planet) < 6]
short_planets
# ['Venus', 'Earth', 'Mars']

# str.upper() returns an all-caps version of a string
loud_short_planets = [planet.upper() + '!' for planet in planets if len(planet) < 6]
loud_short_planets
# ['VENUS!', 'EARTH!', 'MARS!']

[
    planet.upper() + '!'
    for planet in planets
    if len(planet) < 6
]
# ['VENUS!', 'EARTH!', 'MARS!']

[32 for planet in planets]
# [32, 32, 32, 32, 32, 32, 32, 32]

def count_negatives(nums):
    n_negative = 0
    for num in nums:
        if num < 0:
            n_negative = n_negative + 1
    return n_negative

def count_negatives(nums):
    return len([num for num in nums if num <0])

def count_negatives(nums):
    # Reminder: in the lesson_3 exercises, we learned about a quirk of Python where it calculates something like True + True + False + True to be equal to 3
    return sum([num < 0 for num in nums])

## Excercise

# 1
def has_lucky_number(nums):
    for num in nums:
        if num % 7 == 0:
            return True
    return False

def has_lucky_number(nums):
    return any([num % 7 == 0 for num in nums])

# 2
def elementwise_greater_than(L, thresh):
    """Return a list with the same length as L, where the value at index i is 
    True if L[i] is greater than thresh, and False otherwise.
    
    >>> elementwise_greater_than([1, 2, 3, 4], 2)
    [False, False, True, True]"""
    res = []
    for ele in L:
        res.append(ele > thresh)
    return res

def elementwise_greater_than(L, thresh):
    return [ele > thresh for ele in L]

# 3
def menu_is_boring(meals):
    """Given a list of meals served over some period of time, return True if the
    same meal has ever been served two days in a row, and False otherwise"""
    for i in range(len(meals) - 1):
        if meals[i] == meals[i + 1]:
            return True
    return False

# 4
# play_slot_machine()

# def estimate_average_slot_payout(n_runs):
#     """Run the slot machine n_runs times and return the average net profit per run.
#     Example calls (note that return value is nondeterministic!):
#     >>> estimate_average_slot_payout(1)
#     -1
#     >>> estimate_average_slot_payout(1)
#     0.5
#     """
#     # play slot machine n_runs times, calculate payout of each
#     payouts = [play_slot_machine() - 1 for i in range(n_runs)]
#     # Calculate the average value
#     avg_payout = sum(payouts) / n_runs
#     return avg_payout
