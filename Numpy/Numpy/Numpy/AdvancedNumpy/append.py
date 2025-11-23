"""
if we have to add an element in the array at the end of the array we can use .append() for adding the element
Syntax-np.append(array,value)
"""
import numpy as np
arr1=np.array([10,20,30,40])
print(arr1)
arr2=np.append(arr1,[1,2,3,4])
print(arr2)