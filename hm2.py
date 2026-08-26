import random


def get_numbers_ticket(min, max, quantity):
    numbers = set()

    if min < 1 or max > 1000 or min > max or quantity < min or quantity > max or max - min + 1 < quantity:
        return []

    while len(numbers) < quantity:
        numbs = random.randint(min, max)
        numbers.add(numbs)

    numbers = list(numbers)
    numbers.sort()

    return numbers
