# import numpy as np

# numbers = np.array([10, 20, 30, 40, 50])
# numbers = numbers * 2
# print(numbers)
# print(np.sum(numbers))
# print(np.mean(numbers))


# import numpy as np

# names = np.array([
#     [["akash", "ayush"],
#      ["ramos", "grok"]],

#     [["rahul", "amit"],
#      ["rohit", "virat"]]
# ])

# print(names)
# print("Dimensions:", names.ndim)
# print("Shape:", names.shape)

# print(names[0,0,0])


# import numpy as np

# arr = np.array([
#     [10, 20, 30],
#     [40, 50, 60],
#     [70, 80, 90]
# ])

# print(arr[:, 0:2])  #coloumn slicing
# print(arr[0:2])  #row slicing
# print(arr[0:2, 0:2])



# import numpy as np

# arr1 = np.array([[1,2,3,4],[1,2,3,4],[1,2,3,4],[1,2,3,4]])
# arr2 = np.array([[1],[2],[3],[4]])

# print(arr1.shape)
# print(arr2.shape)

# print(arr1*arr2)


# import numpy as np

# array1 = np.array([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]])

# array2 = np.array([
#     [1],
#     [2],
#     [3],
#     [4],
#     [5],
#     [6],
#     [7],
#     [8],
#     [9],
#     [1]
# ])

# print(array1*array2)




# import numpy as np

# arr = np.array([[1,2,3,4],[5,6,9,7]])

# print(np.sum(arr))
# print(np.mean(arr))
# print(np.std(arr))
# print(np.var(arr))
# print(np.min(arr))
# print(np.argmin(arr))
# print(np.max(arr))

# print(np.sum(arr, axis = 0))
# print(np.sum(arr, axis = 1))



# import numpy as np

# ages = np.array([[21,14,15,30],[12,45,78,69]])

# teenager = ages[ages < 18]
# adults = ages[(ages >= 18) & (ages < 65)]
# even = ages[ages % 2 == 0]
# odd = ages[ages % 2 != 0]
# print(teenager)
# print(adults)
# print(even)
# print(odd)


# np.where(condition, value_if_true, value_if_false)
# adults = np.where(ages >= 18, ages, 0)
# print(adults)

# import numpy as np

# rng = np.random.default_rng(seed=1)

# print(rng.integers(1,567, size =(3,2)))



# import numpy as np
# np.random.seed(seed=0)
# print(np.random.uniform(-1,1, size = (3,6)))


import numpy as np

rng = np.random.default_rng()

fruits = np.array(["apple", "orange", "banana", "coconut", "pineapple"])

fruits = rng.choice(fruits, size = (3,2))

print(fruits)