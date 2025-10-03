
num_list = [33, 42, 5, 66, 77, 22, 16, 79, 36, 62, 78, 43, 88, 39, 53, 67, 89, 11]
value = sorted(num_list);
print(sorted(num_list))

count = 0

for i in range(len(num_list)):
   
    count += 1

   
    if value > 45:
        print(value, "Over 45")
    else:
        print(value, "Under 45")

    if value == 36:
        print("Number found at position:", i)
        break   


print("Total count:", count)