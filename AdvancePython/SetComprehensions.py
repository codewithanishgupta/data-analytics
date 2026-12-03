# Set comprehensions remove duplicates automatically.

values = [1, 2, 2, 3, 3, 4]

unique_squares = {x * x for x in values}

print(unique_squares)


# Nested Comprehensions
pairs = [(x, y) for x in [1, 2] for y in [3, 4]]

print(pairs)

# another

new_pairs = []
for i in [1,2]:
    for j in [3,4]:
        new_pairs.append((i,j))
        
print("\n",new_pairs)