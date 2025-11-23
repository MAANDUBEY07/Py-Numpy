#randint()-->this is used to generate a random integer
#syntax--->randint(start,stop)
import numpy as np
import sys
randnum=np.random.randint(1,6)#we use random for calling random module in which randint() is present
print(randnum)

randarray=np.array([np.random.randint(1,7,size=(3,2))])
print(randarray)