def get_numbers():
    for i in range(5):
        yield i
        
for x in get_numbers():
    print(x)
    
    
# list
numbers = [i for i in range(5)]
print(numbers)

# generator
numbers = (i for i in range(5))
print(numbers)
print(next(numbers))
print(next(numbers))
print(next(numbers))


print("next\n")


# generators are useful : data large,data comes from file

def read_lines(filepath):
    with open(filepath) as file:
        for line in file:
            yield line.strip()
            

gen = (x * x for x in range(3))
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 4




def complex_calc(i):
    # Some complex calculations here
    return i*i

def get_numbers():
    for i in range(5):
        yield complex_calc(i)

a = get_numbers()
# print(a, type(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a)) 