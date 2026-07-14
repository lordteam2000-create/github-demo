import random

def roll(sides):
    return random.randint(1, sides)

def roll_many(count, sides):
    return [roll(sides) for _ in range(count)]

rolls = roll_many(3, 6)
print("You rolled:", rolls)
print("Total:", sum(rolls))
