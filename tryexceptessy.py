
try:
    # Step 1: Write essay into file
    with open("essay.txt", "w") as file:
        essay = """My Favourite Season

        My favourite season is spring. The weather is pleasant,
        flowers bloom everywhere, and the days are neither too hot
        nor too cold. I enjoy going outside, playing with friends,
        and seeing the beauty of nature in spring."""
        file.write(essay)

    print("✅ Essay written successfully!")

    # Step 2: Read essay from file
    with open("essay.txt", "r") as file:
        content = file.read()
        print("\n📖 Reading Essay from File:\n")
        print(content)

except Exception as e:
    print("⚠️ Error occurred:", e)