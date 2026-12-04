# Essa é a minha branch, arthur;


import random
import time

def check_even_odd(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"

def generate_random_number():
    return random.randint(1, 2**10)

while True:
    num = generate_random_number()
    print(f"{num} is {check_even_odd(num)}")
    time.sleep(1)
