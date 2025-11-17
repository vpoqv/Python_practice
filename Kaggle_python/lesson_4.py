## Tutorial

# Lists
planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

hands = [
    ['J', 'Q', 'K'], 
    ['6', 'A', 'K'], # Comma after the last element is optional
]

# Indexing
planets[0]
# 'Mercury'

planets[-1]
# 'Neptune'

planets[-2]
# 'Uranus'

# Slicing
planets[0:3]
# ['Mercury', 'Venus', 'Earth']

planets[3:]
# ['Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

# All the planets except the first and last
planets[1:-1]
# ['Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus']

# The last 3 planets
planets[-3:]
# ['Saturn', 'Uranus', 'Neptune']

# Changing lists
planets[3] = 'Malacandra'

planets[:3] = ['Mur', 'Vee', 'Ur']

# List functions
len(planets)
# 8

# The planets sorted in alphabetical order
sorted(planets)

# Interlude: objects
x = 12
# x is a real number, so its imaginary part is 0
print(x.imag)
# 0

x.bit_length()
# 4

# List methods
planets.append('Pluto')
planets
# ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto']

planets.pop()
# 'Pluto'

planets
# ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']

# Searching lists
planets.index('Earth')
# 2

# Is Earth a planet?
"Earth" in planets
# True

# Tuples
t = (1, 2, 3)
t = 1, 2, 3 # equivalent to above
t
# (1, 2, 3)

x = 0.125
x.as_integer_ratio()
# (1, 8)

numerator, donominator = x.as_integer_ratio()
print(numerator / donominator)
# 0.125

a = 1
b = 0
a, b = b, a
print(a, b)
# 0 1

## Excercise

# 1
def select_second(L):
    """Return the second element of the given list. If the list has no second element, return None"""
    if len(L) < 2:
        return None
    return L[1]

# 2
def losing_team_captain(teams):
    """Given a list of team, where each team is a list of names, return the 2nd player (captain) from the last listed team"""
    return teams[-1][1]

# 3
def purple_shell(racers):
    """Given a list of racers, set the first place racer (at the front of the list) to last
    place and vice versa.
    
    >>> r = ["Mario", "Bowser", "Luigi"]
    >>> purple_shell(r)
    >>> r
    ["Luigi", "Bowser", "Mario"]
    """
    temp = racers[0]
    racers[0] = racers[-1]
    racers[-1] = temp

def purple_shell(racers):
    racers[0], racers[-1] = racers[-1], racers[0]

# 4
a = [1, 2, 3]
b = [1, [2, 3]]
c = []
d = [1, 2, 3][1:]

lengths = [3, 2, 0, 2]

# 5
def fashionably_late(arrivals, name):
    """Given an ordered list of arrivals to the party and a name, return whether the guest with that
    name was fashionably late"""
    order = arrivals.index(name)
    return order >= len(arrivals) / 2 and order != len(arrivals) - 1

