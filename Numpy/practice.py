# import numpy as np
# x= 10
# y = 51
# arr = np.arange(x,y)
# print(arr)

# 2---import numpy as np

# arr1 = np.array(["akash","ayaush"])

# arr2 = np.array([
#     ["prakash","Nisha"],
#     ["Rajay","vihan"]
# ])

# arr3 = np.array([
# [
#     ["prakash","Nisha"],
#     ["Rajay","vihan"]
# ],
# [
#     ["Jrakash","Tisha"],
#     ["Kajay","Mihan"]
# ],
# ]
# )


# print(arr1.ndim)
# print(arr2.ndim)
# print(arr3.ndim)


#3--- import numpy as np

# arr = np.array([
#     ["prakash","Nisha","prakash","Nisha"],
#     ["Rajay","vihan","prakash","Nisha"],
#     ["Rajay","vihan","prakash","Nisha"]
# ])

# print(arr.shape)


# 4--import numpy as np

# arr = np.arange(10,30)
# print(arr.size)

# import numpy as np

# arr = np.array([10,30,56,45,88,96,36,12])

# print(arr.dtype)


# import numpy as np

# arr1 = np.array([0,0,0,0,0,0,0,0,0,0])
# arr2 = np.array([[1,1,1],[1,1,1],[1,1,1]])

# print(arr1)
# print(arr2.shape)


# import numpy as np

# arr = np.arange(1,101,5)
# print(arr)

# import numpy as np

# arr = np.linspace(1,100,2)
# print(arr)


# import numpy as np

# arr = np.random.randint(1,100)
# print(arr)

# import numpy as np

# arr = np.arange(1,13).reshape(3,4)
# print(arr)


import numpy as np

arr = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

print(arr[0])
print(arr[:,0])
print(arr[2,3])
print(arr[:2, :3])
print(arr[:, -2:])