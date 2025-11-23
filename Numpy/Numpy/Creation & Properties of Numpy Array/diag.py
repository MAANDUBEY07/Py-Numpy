#diag()-->is use to extract/construct a diagonal from the 2D-matrix
#synatx used-->diag(v,k=0)

import numpy as np
 
#------COnstruct------------
matrix=np.array([101,202,303,404])
print("the cosntruction of matrix array:\n"+str(np.diag(matrix,k=0)))
print("the cosntruction of matrix array:\n"+str(np.diag(matrix,k=1)))
print("the cosntruction of matrix array:\n"+str(np.diag(matrix,k=2)))

#--------Extract-------------
matrix1=np.arange(101,117).reshape(4,4)#here just like shape we used reshape(m,n)-->where m-->row and n--->column 
print(matrix1)
print("the extraction of matrix1:"+str(np.diag(matrix1,k=0)))
print("the extraction of matrix1:"+str(np.diag(matrix1,k=1)))