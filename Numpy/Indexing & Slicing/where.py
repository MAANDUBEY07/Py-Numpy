"""
we wuse

where() , to check a condition and if true it will be replace by (X) and false then by (Y)

syntax-np.where(condition,x,y)
true-x
false-y
"""
import numpy as np
arr=np.array([1,2,3,4,5,6,7,8,9,10])
print(np.where(arr%2!=0,1,0))# checks if the remainder is zero or not 
"""
if the remainder is zero it is replaced by ---> 0
if the remainder is not zero it is replaced by ---> 1

"""