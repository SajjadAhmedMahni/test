
fruit = ['mango', 'apple', 'orange', 'banana', 'grapes']

for i in range(5):
    for k in range(5):
        if fruit[i] < fruit[k]:
            fruit[i], fruit[k] = fruit[k], fruit[i]

print(fruit)