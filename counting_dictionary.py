data = [1, 2, 2, 3, "Ali", "Reza", "Majid", 3, 3, 1, "Ali", "Majid", 1 , 5]
freq = {}
for item in data:
    if item in freq:
        freq[item] += 1
    else:
        freq[item] = 1
print(f"Main list of str,int: {data}")
print(f"frequency of dictionary: {freq}")
