#creating an array of object type
import numpy as np
mynd=np.array([410,"yesSir","hello there","True or False",True,],dtype=object)
print(mynd)
print("The type of mynd is :"+str(mynd.dtype))