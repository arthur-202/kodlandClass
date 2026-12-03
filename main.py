import random
import time

def generate_random_number():
    return random.randint(1, 2**10)

while True:
    print(generate_random_number())
    time.sleep(1)
