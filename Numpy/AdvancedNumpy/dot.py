"""
it is just dot product of matrix
syntax=np.dot(arr)
"""
import numpy as np
arr=np.arange(1,10).reshape(3,3)
arr1=np.arange(11,20).reshape(3,3)
print(np.dot(arr,arr1))