import numpy as np
lst1=[1,7,8,17,18,33,45]
lst2=[1,2,3,4,5,6,7]
print("length od both lists:",len(lst1),len(lst2))
print("List:",lst1,lst2)
array=np.array(lst1)
print("index of list1:",array[-1])
print("slicing of list1:",array[0:6])
array1=np.array(lst2)
print("index of list2:",array1[-1])
print("slicing of list2:",array1[0:6])
print("add two arrays:",array+array1)
print("addition:",np.add(array,array1))
print("sum:",np.sum(array1))
print("mean=",np.mean(array1))
print("variance:",np.var(array1))
print("dimension of array:",array.ndim)
print("dimension of array1",array1.ndim)
