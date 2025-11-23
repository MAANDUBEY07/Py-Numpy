"""
np.isnan()-->it is used for checking if in a array there is an number or not (only for numeric value)

if it is there then it will return -->false
if not then it will return --> true

****** Note *******

    we cannot compare two nan value (nan-not a number)
"""
import numpy as np
arr=np.array([1,2,3,4,5,np.nan,6,7,8,9,np.nan])


print(np.isnan(arr))