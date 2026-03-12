import random

def get_numbers_ticket(min, max, quantity):

    if min < 1 or max > 1000 or min > max or quantity > (max - min + 1):
        return []

    my_numbers = set()

    while len(my_numbers) < quantity:
        number = random.randint(min, max)
        my_numbers.add(number)

    return sorted(my_numbers)

# Приклад використання функції:
print(get_numbers_ticket(1, 49, 6))