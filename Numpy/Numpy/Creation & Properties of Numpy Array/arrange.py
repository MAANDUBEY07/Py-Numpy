#arange() is used when we have to create a sequence of number in form of array
#Syntax used:arange(start,stop,step)

import numpy as np
array1=np.arange(1,15,3)#here 1-->start , 15-->is end point which will be excluded 
#(i.e 14(lastnumber) ) , 3---> is the gap between every number in sequence
print(array1)

#+str()-->used for convertig a non-string value into a string and (+)

print("the size of array1:"+str(array1.size))#size-->used for no.of elements
print("the dimension of array1:"+str(array1.ndim))#ndim-->used for getting dimension information (axes)
print("the shape of array1:"+str(array1.shape))#shape-->returns the dimension in tuples

