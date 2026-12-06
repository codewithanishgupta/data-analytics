import numpy as np


# Python list:

data = [1, 2, 3, 4]
result = []

for x in data:
    result.append(x * 2)
    
print(result)


# NumPy array:

data = np.array([1, 2, 3, 4])
result = data * 2

print(result)
print()

# Creating NumPy Arrays

a = np.array([10, 20, 30])
b = np.zeros(5)
c = np.ones(3)
d = np.arange(1, 6)

print(a)
print(b)
print(c)
print(d)
print()

# NumPy allows operations on entire arrays:

a = np.array([1, 2, 3,4,5,6])

result=a + 10
print(result)
result=a * 2
print(result)
result=a > 1
print(result)

print("Basic Useful Operations")

print(a.sum())
print(a.mean())
print(a.min())
print(a.max())


print("Two and Three Dimensional Arrays \n")

matrix = np.array([[1, 2], [3, 4]])
tensor = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print(matrix)
print()
print(tensor)