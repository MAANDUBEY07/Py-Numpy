"""
here we will understand how we can modify the array 

inserting element  

Syntax-np.insert(array,index,value,axis=None)
array-
index-
value-
axis=0-->row
axis=1-->column
"""

import numpy as np
arr1=np.arange(1,7).reshape(2,3)
print(arr1)
arr2=np.insert(arr1,2,10,axis=0)
print(arr2)