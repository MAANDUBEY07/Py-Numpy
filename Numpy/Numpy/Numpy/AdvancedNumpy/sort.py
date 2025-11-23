"""
Here we have something important --> SORTING

in this chapter we will understand about the sorting of an array in which ascending,descending
also a with some other types on how wcan represent a array 

syntax-np.sort(array,values)
"""
import numpy as np
arr=np.array([10,20,30,40,50,60,7,2,19,6,100,154,84,465])
print(np.sort(arr))
print(-np.sort(-arr))#using the ( - ) will help us to descend the array

"""
OTHER TYPE OF ARRAY CREATION 
we joined two list , in a strcutre way using dtype and record line with syntax and then using them 
in np.array
"""
myval=[91,65,78,48]
myname=["Maan","Rohit","Sameer","Dhruv"]

dtype=[('Name','U20'),('Marks','i4')]
records=(list(zip(myname,myval)))
myarr=np.array(records,dtype=dtype)

print(np.sort(myarr)) 


