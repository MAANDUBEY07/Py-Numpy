#astype()---> it is used for type conversion for numpy module
import numpy as np
arr=np.array([6.4,4.9,7.6])
print(arr.dtype)#we know dtype is used for checking data type of an element
arr1=arr.astype(int)
print(arr1)
print(arr1.dtype)