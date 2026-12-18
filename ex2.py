>>> a = np.array([[1,2],[3,4]])
>>> a
array([[1, 2],
       [3, 4]])
>>> b = np.array([[5,6]])
>>> b
array([[5, 6]])
>>> c = np.append(a,b,axis=0)
>>> c
array([[1, 2],
       [3, 4],
       [5, 6]])
