import numpy as np
import sys
arr=[1,2,3]
nparray=np.array([10,20,30,40,50])
print(nparray+21)#vector operation 
#print(arr+21) it will show error 

#-----------SPACE----------------------

myl1=[i for i in range(10,100000)] 
myndl1=np.array(myl1)
print("Size of list:",sys.getsizeof(myl1)) #less memory efficent compare to numpy array
print("Size of numpy array:",sys.getsizeof(myndl1)) 

#------------TIME----------------------
from datetime import datetime
print("Time taken for ")