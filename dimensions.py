import numpy as np

scaler = np.array(10)

vector = np.array([10,20,30])

matrix = np.array([
    [1,2,3],
    [2,3,4]
])

tensor = np.array([
    [[1,2,3],[4,5,6]],
    [[7,8,9],[10,11,12]]
])

print("Scaler:",scaler.ndim)
print("Vector:",vector.ndim)
print("Matrix:",matrix)
print("Tensor:",tensor)