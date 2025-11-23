"""
A sequence of array is joined along a new axis.

simple story

stack()--> joins array along a new axis

it has two types
1) vstack()--> it returns the array by stacking them vertically . increase size in row
2) hstack()-->it return the array by stacking them horizontally . increase size in column
3) dstack()-->it return the array by stacking them in 3rd axis  . increase size in depth/height
"""
import numpy as np
arr1=np.array([1,2,3,4])
arr2=np.array([7,8,9,10])
print(np.stack((arr1,arr2)))
print(np.hstack((arr1,arr2)))
print(np.vstack((arr1,arr2)))
print(np.dstack((arr1,arr2)))

