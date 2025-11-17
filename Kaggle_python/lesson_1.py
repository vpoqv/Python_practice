## Tutorial

spam_amount = 0
print(spam_amount)
# 0

spam_amount = spam_amount + 4

if spam_amount > 0:
    print("But I don't want ANY spam!")
# But I don't want ANY spam!

viking_song = "Spam " * spam_amount
print(viking_song)
# Spam Spam Spam Spam 

# Numbers and arithmetic in Python
type(spam_amount)
# int

type(19.95)
# float

# a // b -> quotient of a and b, removing fractional parts
# a % b -> integer remainder after division of a by b
# a ** b -> a raised to the power of b / a ** 0.5 -> route a

print(5 // 2)
# 2

# Order of operations
-3 + 4 * 2
# 5

hat_height_cm = 25
my_height_cm = 190
total_height_meters = (hat_height_cm + my_height_cm) / 100
print("Height in meters =", total_height_meters)
# Height in meters = 2.15

# Builtin functions for working with numbers
print(min(1, 2, 3))
# 1

print(abs(-32))
# 32

print(float(10))
print(int(3.33))
print(int('807') + 1)
# 10.0
# 3
# 808

## Excercise

# 1
pi = 3.14159
diameter = 3

# Create a variable called 'radius' equal to half the diameter
radius = diameter / 2

# Create a variable called 'area', using the formula for the area of a circle: pi times the radius squared
area = pi * radius ** 2

# 2
a = [1, 2, 3]
b = [3, 2, 1]

# Swap the values to which a and b refer
tmp = a
a = b
b = tmp

# 3
# Alice, Bob and Carol have agreed to pool their Halloween candy and split it evenly among themselves. For the sake of their friendship, any candies left over will be smashed

alice_candies = 121
bob_candies = 77
carol_candies = 109

total_smash = (alice_candies + bob_candies + carol_candies) % 3