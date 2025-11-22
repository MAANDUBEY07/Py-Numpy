"""
here we will use the numpy and will ease our problem which we faced in the problem.py
"""
import numpy as np
prices=np.array([100,270,600])
discount=7
disprices=prices-(prices*discount/100)
print(disprices) 

"""
As we can see the due to conversion of prices using np.array , so after all operation the output came in array
also less lines of code , & MAINLY the thing we didnt have to use loops which will be helpful when we will
operate on big data's
"""