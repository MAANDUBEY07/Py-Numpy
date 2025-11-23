"""
here we will unsderstand how we can reverse the axis of the matrix like
row-->column
column-->row
we will use .transpose()
"""
import numpy as np
arr1=np.arange(1,7).reshape(2,3)
print(arr1)
arr2=np.transpose(arr1)
print(arr2)