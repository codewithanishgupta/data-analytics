# Instead of writing a loop

'''
numbers = [1,2,3,4]

squre = []

for x in numbers:
    squre.append(x*x)
    
print(squre)
'''

# You can write:

numbers = [1,2,3,4]
squre = [x*x for x in numbers]
print(squre)