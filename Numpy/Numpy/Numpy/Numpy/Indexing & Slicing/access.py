#accessing elements and indexing of elements
#it start with 0 index
#arr[]-->1D array
#arr[row,column]-->2D array
import numpy as np
arr=np.array([10,20,30,40])
print(arr[0])
print(arr[-1])
print(arr[2])


"""
Accessing 3D array

"""
arr1=np.arange(10,25).reshape(3,5)
print(arr1)
print("\n",arr1[0,4])
