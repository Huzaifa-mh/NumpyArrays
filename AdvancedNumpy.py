import numpy as np


def AdvancedNumpy():

# #Adding element in the array (INSERT)

    # In 1D array
#     array = np.array([10, 20, 30, 40, 50, 60])
#     new_array = np.insert(array, 3, 35)
#     print(new_array)
    
#     # In 2D array
#     array_2D = np.array([[1,2,3],[4,5,6]])
#     new_array_2D = np.insert(array_2D, 3, [4, 7], axis=1)
#     print(f"Original 2D array : {array_2D}, after inserting some values it becomes {new_array_2D}")

# #(APPEND)

#     new_append_array = np.append(array, [70, 80])
#     print(new_append_array)
    
# #(CONCATENATE)
#     arr1 = np.array([1,2,3])
#     arr2 = np.array([4,5,6])
    
#     concat_array = np.concatenate((arr1, arr2))
#     print(concat_array)

#     # append = np.append(arr1, arr2)
#     # print(f"To check the append as concatenate = {append}")
#     # Yes! append work same as the concatenate function but one for 1D array, but if we are working with multi dimensional array so concatenate is better as it accept the tuple of array and with the axis we have more control of it .
    
# #DELETE
#     array2 = np.array([[1,2,3], [4,5,6]])
#     new_array2 = np.delete(array2, 0, axis=1)
#     print(new_array2)
    
# #Stacking
#  vstack()
#  hstack()

    arr1 = np.array([1,2,3])
    arr2 = np.array([4,5,6])
    print(f"Using vstack i.e row-wise: {np.vstack((arr1, arr2))}")
    print(f"Using hstack i.e column-wise: {np.hstack((arr1, arr2))}")
    
# #Splitting
    # np.split(array, no of splits)
    # np.hsplit()
    # np.vsplit()
    
    array = np.array([10, 20, 30, 40, 50, 60, 70, 80])
    array_2D = np.array([[1,2,3, 21, 211, 213], [4,5,6, 123, 3541, 1315]])
    print(f"Splitting equally : {np.split(array, 2)}")
    print(f"Splitting vertically : {np.vsplit(array_2D, 2)}")
    print(f"Splitting horizontally : {np.hsplit(array_2D, 2)}")
if __name__ == "__main__":
    AdvancedNumpy()