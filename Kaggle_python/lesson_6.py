## Tutorial

# Strings

# String Syntax
x = "Pluto is a planet"
y = "Pluto is a planet"
x == y
# True

print("Pluto's a planet!")

'Pluto\'s a planet!'

# Whay you type: \', Whay you get: '
# Whay you type: \"", Whay you get: ""
# Whay you type: \\, Whay you get: \
# Whay you type: \n, example: "1\n2 3", print(example): 1
#                                                       2 3

triplequoted_hello = """hello
world"""
print(triplequoted_hello)
# hello
# world

print("hello")
print("world")
print("hello", end = '')
print("pluto", end = '')
# hello
# world
# hellopluto

# Strings are sequences
# Indexing
planet = 'Pluto'
planet[0]
# 'P'

# Slicing
planet[-3:]
# 'uto'

len(planet)
# 5

[char + '! ' for char in planet]
# ['P! ', 'l! ', 'u! ', 't! ', 'o! ']

# String methods
claim = "Pluto is a planet!"
claim.upper()
# 'PLUTO IS A PLANET!'

claim.lower()
# 'pluto is a planet!'

# Serching for the first index of a substring
claim.index('plan')
# 11

claim.startswith(planet)
# True

claim.endswith('planet')
# False
# because of missing exclamation mark

# Going between strings and lists: .split() and .join()
words = claim.split()
words
# ['Pluto', 'is', 'a', 'planet!']

datestr = '1956-01-31'
year, month, day = datestr.split('-')

'/'.join([month, day, year])
# '01/31/1956'

' 👏 '.join([word.upper() for word in words])
# 'PLUTO 👏 IS 👏 A 👏 PLANET!'

# Building strings with .format()
planet + ', we miss you.'
# 'Pluto, we miss you.'

position = 9
planet + ", you'll always be the " + str(position) + "th planet to me"
# "Pluto, you'll always be the 9th planet to me."

"{}, you'll always be the {}th planet to me.".format(planet, position)
# "Pluto, you'll always be the 9th planet to me."

pluto_mass = 1.303 * 10**22
earth_mass = 5.9722 * 10**24
population = 52910390
# 2 decimal points  3 decimal points, format as percent  separate with commas
"{} weighs about {:.2} kilograms ({:.3%} of Earth's mass). It is home to {:,} Plutonians.".format(planet, pluto_mass, pluto_mass / earth_mass, population,)
# "Pluto weighs about 1.3e+22 kilograms (0.218% of Earth's mass). It is home to 52,910,390 Plutonians."

# Referring to format() arguments by index, starting from 0
s = """Pluto's a {0}.
No, it's a {1}.
{0}!
{1}!""".format('planet', 'dwarf planet')
print(s)
# Pluto's a planet.
# No, it's a dwarf planet.
# planet!
# dwarf planet!

# Dictionaries
numbers = {'one':1, 'two':2, 'three':3}

numbers['one']
# 1

numbers['eleven'] = 11
numbers
# {'one': 1, 'two': 2, 'three': 3, 'eleven': 11}

numbers['one'] = 'Pluto'
numbers
# {'one': 'Pluto', 'two': 2, 'three': 3, 'eleven': 11}

planets = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
planet_to_initial = {planet: planet[0] for planet in planets}
planet_to_initial
# {'Mercury': 'M', 'Venus': 'V', ...}

'Betelgeuse' in planet_to_initial
# False

for k in numbers:
    print("{} = {}".format(k, numbers[k]))
# one = Pluto
# two = 2
# three = 3
# eleven = 11

# Get all the initials, sort them alphabetically, and put them in a space-separated string
' '.join(sorted(planet_to_initial.values()))
# 'E J M M N S U V'

for planet, initial in planet_to_initial.items():
    print("{} bdgins with \"{}\"".format(planet.rjust(10), initial))
# Mercury begins with "M"
# Venus begins with "V"
# ...

## Exercise

# 0
e = '\n'
length = 1

# 1
def is_valid_zip(zip_code):
    return len(zip_code) == 5 and zip_code.isdigit()

# 2
def word_search(doc_list, keyword):
    """
    Takes a list of documents (each document is a string) and a keyword. 
    Returns list of the index values into the original list for all documents 
    containing the keyword.

    Example:
    doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
    >>> word_search(doc_list, 'casino')
    >>> [0]
    """
    # list to hold the indices of matching documents
    indicies = []
    # Iterate through the indices (i) and elements (doc) of documents
    for i, doc in enumerate(doc_list):
        # Split the string doc into a list of words (according to whitespace)
        tokens = doc.split()
        # Make a transformed list where we 'normalize' each word to facilitate matching
        # Periods and commas are removed from the end of each word, and it's set to all lowercase
        normalized = [token.rstrip('.,').lower() for token in tokens]
        # Is there a match? If so, update the list of matching indices
        if keyword.lower() in normalized:
            indicies.append(i)
    return indicies

# 3
def multi_word_search(doc_list, keywords):
    """
    Takes list of documents (each document is a string) and a list of keywords.  
    Returns a dictionary where each key is a keyword, and the value is a list of indices
    (from doc_list) of the documents containing that keyword

    >>> doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
    >>> keywords = ['casino', 'they']
    >>> multi_word_search(doc_list, keywords)
    {'casino': [0, 1], 'they': [1]}
    """
    keyword_to_indices = {}
    for keyword in keywords:
        keyword_to_indices[keyword] = word_search(doc_list, keyword)
    return keyword_to_indices

