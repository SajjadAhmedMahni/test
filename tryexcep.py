
items = [1, 2, 3, 4, 5]

try:
    item = items[6]   # Trying to access an index that does not exist
    print(item)
except IndexError:
    print("Item does not exist in the list")






# Handling ZeroDivisionError
def divide_by(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero. Returning 0 instead.")
        return 0

ans = divide_by(40, 0)
print(ans)