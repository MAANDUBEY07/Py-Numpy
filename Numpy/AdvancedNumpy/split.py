"""
here we will understand about splitting of an array , and its importance

Splitting of an array is used for 
--> Optimizing computational tasks(large --> small
--> Enhancing data organisation
--> Improving Overall Efficency  in numerical computing and data analysis workflows

types of split-->

-->split()
-->hsplit()
-->vsplit()
-->dsplit()
-->array_split()

"""

import numpy as np 
arr=np.array([1,2,3,4,5,6,7,8,9,10,11])
arr1=np.array([1,2,3,4,5,6,7,8,9])
arr2=np.arange(1,10).reshape(3,3)
arr3=np.arange(1,28).reshape(3,3,3)
print(np.split(arr1,3))
print(np.hsplit(arr2,3))
print(np.vsplit(arr2,3))
print(np.dsplit(arr3,3))
#print(np.split(arr,3)) --> it will show error 
print(np.array_split(arr,3))#it is used for spliting an unqual array