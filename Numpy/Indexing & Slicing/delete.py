"""
here we will udnerstand to remove a elements in a array from a specified axis

syntax--->np.delete(arr,obj,axis=none)
axis=0->row
axis=1->column

"""
import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9]).reshape(3,3)
print(arr)
print(np.delete(arr,1))# not mentioned axis so it removed element from a flattern array (1d)
print(np.delete(arr,1,axis=0))# mentioned axis so it removed a axis 