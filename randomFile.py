# Random python code
import random
def random_string(length):
    letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    result = ''.join(random.choice(letters) for i in range(length))
    return result

def random_number(start, end):
    return random.randint(start, end)

def random_list(length, start, end):
    return [random.randint(start, end) for i in range(length)]