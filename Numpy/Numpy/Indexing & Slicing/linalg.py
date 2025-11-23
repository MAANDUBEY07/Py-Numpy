"""
here we will understand linalg module , which is used for solving linear algebra query

"""
import numpy as np
arr=np.array([[1,2],[9,8]])
arr1=np.array([[4,5],[6,7]])
print(np.linalg.inv(arr))
print(np.linalg.matrix_power(arr,2))
print(np.linalg.det(arr))
print(np.linalg.solve(arr1,arr))