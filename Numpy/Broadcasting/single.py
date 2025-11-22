"""
here we will learn what will happen if we use the one array of different shape with an array of single element

"""

import numpy as np
arr=np.array([10,20,30])
arr1=np.array([6])
arr3=arr*arr1
print(arr3)

"""
as u can see though element were having diff. size it worked cause of spacing for each element
"""