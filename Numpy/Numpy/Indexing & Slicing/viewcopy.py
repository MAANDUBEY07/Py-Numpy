"""

BOTH are used for convverting a ndimensional array (n>1) into 1D array

.ravel()---> it is used to view a array , it will modify the array
.flatten()--> it used to give copy of the collapsed 1D array, it will not modify the array



view()-->it is also for viewing in array, modification happen in the original array will be affected in this view array
copy()-->it is for copying a array,it is an object,modification happen in the original array will not affect the copy array
"""
import numpy as np
arr_2d=np.array([[1,2,3],[4,5,6]])
print(arr_2d)
print(arr_2d.view())
print(arr_2d.copy())
arr_2d[[0,1]]=5
print(arr_2d.ravel())
print(arr_2d.flatten())
print(arr_2d)
print(arr_2d.view())
print(arr_2d.copy())