import random


def get_numbers_ticket(min, max, quantity):
    numbers = set()
    if min > max or min < 1 or max > 1000 or max - min < quantity:
        return []
    while len(numbers) < quantity:
        numbs = random.randint(min, max)
        numbers.add(numbs)
    numbers = list(numbers)
    numbers.sort()

    return numbers
