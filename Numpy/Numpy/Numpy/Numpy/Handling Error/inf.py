"""
here we will see if in my array there is an infinite number or not 
 if there is how we can replace it 

"""
import numpy as np
arr=np.array([1,2,3,np.inf,4,5,6,-np.inf])
"""
we used np.inf for pointing to infinite number

now we will check
"""
print(np.isinf(arr))

"""
we have been showed that there are 2 position where infinte number is present ---->true
now to replace it we have something
"""
cleaned=np.nan_to_num(arr,posinf=0,neginf=0)
print(cleaned)

"""
using the nan_to_num(array,posinf(positive infinite),neginf(negative infinite)) we replaced the 
values
"""