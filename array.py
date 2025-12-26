import numpy as np
lst1=[[1,8],[5,6]]
lst2=[[1,2],[3,5]]
array=np.array(lst1)
array1=np.array(lst2)
'''print(array.ndim)
print(array1.ndim)'''
print("addition of two arrays:",np.add(array,array1))
print("size of array:",np.size(array))
print("size of array1:",np.size(array1))
print("shape of array:",np.shape(array))
print("shape of array1:",np.shape(array1))
print("maximum number in lst1:",np.max(array))
print("minimum number in lst2:",np.min(array1))
print("multiplication of two arrays:",np.dot(array,array1))
