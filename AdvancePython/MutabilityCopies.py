a = [1 ,20,45,78]

b = a ;
print(a);

b.append(23)
print(a)


b = a.copy()
b.append(234)
print(a)


record = {"name": "Anish", "marks": [80, 90]}
copy_record = record.copy()


def add_item(items):
    items.append(10)

data = [1, 2, 3]
add_item(data.copy())

print(data)