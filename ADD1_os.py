import random

num = random.randint(1, 100)
print(f"Random number between 1 and 100: {num}")

print("This is a simple Python script that generates a random number between 1 and 100.")

items = ["apple", "banana", "cherry", "date", "elderberry"]
random_item = random.choice(items)


print(f"Randomly selected item from the list: {random_item}")

random_numbers = random.sample(range(1, 100), 5)