num_list = [33, 42, 5, 66, 77, 22, 16, 79, 36, 62, 78, 43, 88, 39, 53, 67, 89, 11]


count = 0


results = []

for i, value in enumerate(num_list):
    
    count += 1

   
    if value > 45:
        results.append(f"Index {i}: {value}  Over 45")
    else:
        results.append(f"Index {i}: {value}  Under 45")

    if value == 36:
        results.append(f" Number 36 found at position: {i}")
        break   


results.append(f" Total count: {count}")

print("Detailed List View")
for item in results:
    print(item)