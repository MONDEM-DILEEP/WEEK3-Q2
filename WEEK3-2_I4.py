import numpy as np
arr = np.array([[10,30,23],
               [23,25,1],
               [32,35,75]])
print("2D array : ",arr)
print("rows and coloumns in 2d array : ",arr.shape)
print("size of 2D array : ",arr.size)
print("sum of elements in the array : ",np.sum(arr))
print("transpose of the array is : ",arr.T)
print("Element at row 0, column 1:", arr[0][1])
print("Element at row 2, column 2:", arr[2][2])
print("First row:", arr[0])
print("First two rows:", arr[:2])
print("rows aftere second row:", arr[2:])
arr[1][1] = 55
print("Modified array:",arr)

