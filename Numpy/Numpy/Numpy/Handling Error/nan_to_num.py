"""
Here we will see how to replace the nan value to a numeric value which we want 

synatx-np.nan_to_num(array,nan=value) here the default value of nan=0 but we can change as per
our need

"""

import numpy as np
arr=np.array([1,2,3,4,5,np.nan,6,7,8,9,np.nan])

clean=np.nan_to_num(arr)
print(clean)
