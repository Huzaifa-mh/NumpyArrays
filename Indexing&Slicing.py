import numpy as np

def IndexingSlicing():

    array = np.array([10, 20, 50, 30, 40])
    
#Indexing
    # print(f"Element at first = {array[0]} or {array[-5]}")
    # print(f"Element at Last = {array[4]} or {array[-1]}")
    # print(f"Error = {array[10]}") b/c the index number doesnot exsist

#Slicing
    # print(f"Slicing with positive index number {array[1:4]}")
    # print(f"Slicing without giving any arguments {array[:]}")
    # print(f"Slicing without giving any arguments but with step {array[::2]}")
    # print(f"Slicing without giving any arguments but with step negative {array[::-1]} while the original array is {array}") #it will reverse the array.

#Fancy Indexing
    # print(f"{array[[0, 2, 3]]}")
    
#Boolean Masking/Filtering data based on condition
    print(f"Values of array that are greater than 25 is = {array[array > 25]}")
    print(f"Values of array that are divisible by 3 is = {array[array % 3 == 0]}")
    print(f"Values of array that are divisible by 4 is = {array[array % 4 == 0]}")
if __name__ == "__main__":
    IndexingSlicing()