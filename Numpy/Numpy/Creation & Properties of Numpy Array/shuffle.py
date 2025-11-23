#shuffle--->it is used for shuffling the existing random integer array
import numpy as np
import sys 
myrandom=np.array([np.random.randint(1,10,size=(2,5))])
print(myrandom)
np.random.shuffle(myrandom)
shufflerandom=np.array([np.random.shuffle(myrandom)])
print("Size of:",sys.getsizeof(shufflerandom))

print(myrandom)
print("Size of myrandom:",sys.getsizeof(myrandom))