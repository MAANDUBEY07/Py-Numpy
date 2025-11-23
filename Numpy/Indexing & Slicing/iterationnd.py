#iteration in ndarray
"""
if we use to iterate element in array we would have to use many loops DEPENDING upon the dimension of array
1D-1 loop
2D-2 loop and so on, that is why we have a function in numpy where we use:
 
1)nditer()---> where we can iterate through ndimension array
2)ndenumerate()--->it is also used to iterate the array
"""
import numpy as np
arr=np.arange(10,26).reshape(4,4)
for i in np.nditer(arr):
    print(i)

for i,j in np.ndenumerate(arr):
    print(f"the index {i} -> and the element:{j} ")