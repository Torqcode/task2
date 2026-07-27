import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

print("Array:\n", arr)
print("Element at [1, 2]:", arr[1, 2])
print("Sub-matrix slice:\n", arr[:2, 1:])
print("Total sum:", np.sum(arr))
print("Mean value:", np.mean(arr))
print("Element-wise square:\n", arr ** 2)
