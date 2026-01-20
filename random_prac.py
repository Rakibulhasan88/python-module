import random
# help(random)
# print(dir(random))
# print(random.__doc__)

print(random.uniform(1, 10))
print(random.randint(1, 100))
print(random.randrange(1,100,5))

fruits = ['apple', 'banana', 'Cherry']
print(random.choice(fruits))
random.shuffle(fruits)
print(fruits)

def generate_pin():
    return random.randint(1000, 9999)

print(f"Your generated PIN is: {generate_pin()}")