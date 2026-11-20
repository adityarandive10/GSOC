import numpy as np

arr = np.array([10,20,30,40])

print("numpy version:",np.__version__)

print("Array:",arr)
print("Shape:",arr.shape)
print("Dimensions:",arr.ndim)
print("Data type:",arr.dtype)
print("Total elements:",arr.size)



import numpy as np

scalar = np.array(10)

vector = np.array([10, 20, 30])

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

tensor = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(scalar.ndim)
print(vector.ndim)
print(matrix.ndim)
print(tensor.ndim)