"""
here we will learn about removing an element in array 
Syntax=np.delete(array,index,axis=None)
axis=0->row
axis=1->column
"""
import numpy as np 
arr=np.array([[1,2,3],[4,5,6]])
print(arr)
arr1=np.delete(arr,1,axis=0) 
print(arr1) 
"""
in numpy we cannot remove a particular element in a array just like we could have done in list
"""