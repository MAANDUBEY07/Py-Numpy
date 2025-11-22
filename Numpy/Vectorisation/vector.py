"""
vectorization is used to achieve faster array operations 
(like addition, multiplication, subtraction, etc.) by avoiding slow Python loops,
 which become a significant bottleneck when dealing with large inputs

"""
import numpy as np
arr1=np.array([10,20,30,40,50])
print(arr1*100)