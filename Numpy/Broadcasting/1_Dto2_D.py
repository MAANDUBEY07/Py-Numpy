"""
here we will try to understand the arithmetic operation if we operate on 1D array and 2D array

"""
import numpy as np
arr=np.array([[1,2,3],[5,6,7]])
arr1=np.array([4,8,9])
result=arr1+arr
print(result)

"""
as the both array had same dimension that is (3) and they were evenly spaced (same size) the arithmetic operation worked
now we will go to the other problem where we see if they are not having same dimension
"""