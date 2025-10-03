
text = input("Enter some text: ")


with open("essay.txt", "a") as file:
    file.write(text)


with open("essay.txt", "r") as file:
    print("\n File content:")
    print(file.read())