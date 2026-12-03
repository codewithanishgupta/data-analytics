numbers = [1,2,3,4,5,6,7,8,9]

even_numbers = [x for x in numbers if x%2==0 ]
print(even_numbers)


# Transforming Text Data

names = ["Anish","Arjun ","Sujeet  ","Ganga Kumar"]

clean_name = [name.strip().lower() for name in names]

print(names)
print(clean_name)


