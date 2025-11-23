"""
here we will understand how we can join two arrays together
we will use .concatenate() function to join two or more arrays

Syntax-np.concatenate((array1,array2),axis=None)
axis=0-->row
axis=1-->column
"""
import numpy as np
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
arr3=np.concatenate((arr1,arr2),axis=0)
print(arr1)
print(arr2)
print(arr3)
