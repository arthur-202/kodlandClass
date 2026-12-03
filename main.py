# Modificações feitas por: [Gabriel]
import random
import time

def generate_random_number():
    # Isso é ruim
    return random.randint(1, 2**10)


# isso é pior ainda
while True:
    print(generate_random_number())
    time.sleep(1)
