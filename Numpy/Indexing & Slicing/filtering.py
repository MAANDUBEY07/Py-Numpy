"""
we can also use slicing as a conditional slicer 

"""
#Boolean Masking
import numpy as np
arr2=np.arange(1,10)
print(arr2[arr2%2!=0])