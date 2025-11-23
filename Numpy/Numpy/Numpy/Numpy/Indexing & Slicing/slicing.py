"""
slicing --> it is the concept used when we have to access a specific range of elements in a array
syntax-arr[start:stop:step] ----> where the (start) is index where we have to start
(Stop)-->it is the index where the slicing will end *** stop index is excluded when slicing happens 
(step)--> gap between every elements when displayed . default value is set to Zero (0)

"""
import numpy as np
arr=np.arange(10,20)

print(arr)
print(arr[1:5])#here as u can see as the index start from zero and the stop index is actually 5 in slicing but at index stopped at index 4 , cause 5 is excluded
print(arr[:6])#here start value is not intialised but as per default it starts from beginning
print(arr[::2])#here the start(index=0) and stop(index last) both are not intialised but have a given meaning. 
#we have given a step of 2 here.

"""
Interestingly we can reverse a array using slicing negative index
"""
print(arr[::-1])#here as the index is negative the the element display started from ending 

