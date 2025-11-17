## Tutorial

# Booleans
x = True
print(x)
print(type(x))
# True
# <class 'bool'>

def can_run_for_president(age):
    """Can someone of the given age run for president in the US?"""
    # The US Constitution says you must be at least 35 years old
    return age >= 35

print("Can a 19-year-ole run for president?", can_run_for_president(19))
print("Can a 45-year-old run for president?", can_run_for_president(45))
# Can a 19-year-old run for president? False
# Can a 45-year-old run for president? True

3.0 == 3
# True

'3' == 3
# False

def is_odd(n):
    return (n % 2) == 1

print("Is 100 odd?", is_odd(100))
print("Is -1 odd?", is_odd(-1))
# Is 100 odd? False
# Is -1 odd? True

# Combining Boolean Values
def can_run_for_president(age, is_natural_born_citizen):
    """Can someone of the given age and citizenship status run for president in the US?"""
    # The US Constitution says you must be a natural born citizen *and* at least 35 years old
    return is_natural_born_citizen and (age >= 35)

print(can_run_for_president(19, True))
print(can_run_for_president(55, False))
print(can_run_for_president(55, True))
# False
# False
# True

True or True and False
# True
# 'and' is evaluated before 'or', True and False is False, True or False is True

# prepared_for_weather = (
#     have_umbrella
#     or ((rain_level < 5) and have_hood)
#     or (not (rain_level > 0 and is_workday))
# )

# Conditionals
def inspect(x):
    if x == 0:
        print(x, "is zero")
    elif x > 0:
        print(x, "is positive")
    elif x < 0:
        print(x, "is negative")
    else:
        print(x, "is unlike anything I've ever seen...")

inspect(0)
inspect(-15)
# 0 is zero
# -15 is negative

def f(x):
    if x > 0:
        print("Only printed when x is positive; x =", x)
        print("Also only printed when x is positive; x =", x)
    print("Always printed, regardless of x's value; x =", x)

f(1)
f(0)
# Only printed when x is positive; x = 1
# Also only printed when x is positive; x = 1
# Always printed, regardless of x's value; x = 1
# Always printed, regardelss of x's value: x = 0

# Boolean conversion
print(bool(1)) # all numbers are treated as true, except 0
print(bool(0))
print(bool("asf")) # all strings are treated as true, except the empty string ""
print(bool(""))
# Generally empty sequences (strings, lists, and other trpes we've yet to see like lists and tuples)
# are "falsey" and the rest are "truthy"
# True
# False
# True
# False

## Excercise

# 1
def sign(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    else:
        return 0

# 2
def to_smash(total_candies):
    """Return the number of leftover candies that must be smashed after distributing
    the given number of candies evenly between 3 friends.
    
    >>> to_smash(91)
    1
    """
    print("Splitting", total_candies, "candies")
    return total_candies % 3

to_smash(1)
# Splitting 1 candies -> this isn't great grammer

def to_smash(total_candies):
    if total_candies == 1:
        print("Splitting 1 candy")
    else:
        print("Splitting", total_candies, "candies")
    return total_candies % 3

def to_smash(total_candies):
    print("Splitting", total_candies, "candy" if total_candies == 1 else "candies")
    return total_candies % 3

# 3
def prepared_for_weather(have_umbrella, rain_level, have_hood, is_workday):
    return have_umbrella or rain_level < 5 and have_hood or not (rain_level > 0 and is_workday)

# 4
def is_negative(number):
    if number < 0:
        return True
    else:
        return False

def concise_is_negative(number):
    return number < 0

# 5a
def onionless(ketchup, mustard, onion):
    """Return whether the customer doesn't want onion"""
    return not onion

def wants_all_topping(ketchup, mustard, onion):
    """Return whether the customer wants "the works" (all 3 toppings)"""
    return ketchup and mustard and onion

# 5b
def wants_plain_hotdog(ketchup, mustard, onion):
    """Return whether the customer wants a plain hot dog with no toppings"""
    return not (ketchup or mustard or onion)

# 5c
def exactly_one_sauce(ketchup, mustard, onion):
    """Return whether the customer wants either ketchup or mustard, but not both
    (You may be familiar with this operation under the name "exclusive or")"""
    return (ketchup and not mustard) or (mustard and not ketchup)

# 6
def exactly_one_topping(ketchup, mustard, onion):
    """Return whether the customer wants exactly one of the three available toppings on their hot dog"""
    return (int(ketchup) + int(mustard) + int(onion)) == 1

def exactly_one_topping(ketchup, mustard, onion):
    return (ketchup + mustard + onion) == 1

# 7
def should_hit(dealer_total, player_total, player_low_aces, player_high_aces):
    """Return True if the player should hit (request another card) given the current game
    state, or False if the player should stay.
    When calculating a hand's total value, we count aces as "high" (with value 11) if doing so
    doesn't bring the total above 21, otherwise we count them as low (with value 1). 
    For example, if the player's hand is {A, A, A, 7}, we will count it as 11 + 1 + 1 + 7,
    and therefore set player_total=20, player_low_aces=2, player_high_aces=1.
    """
    return False

