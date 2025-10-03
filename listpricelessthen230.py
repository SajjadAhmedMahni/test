product = [
    ["A", 250],
    ["B", 300],
    ["C", 200],
    ["D", 200],
    ["E", 250],
]

for item in product:
    name = item[0]
    price = item[1]

    if price > 230:
        print(name, price)