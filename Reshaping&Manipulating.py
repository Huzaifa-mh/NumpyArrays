import numpy as np

def ReshapingManipulating():
#Reshaping:
    array = np.array([1, 2, 3, 4, 5, 6])
    Reshaped_array = array.reshape(2,3)
    Reshaped_array_autodetect = array.reshape(-1,2) #automatically figure out the number of rows
    print(Reshaped_array)
    print(Reshaped_array_autodetect)
    print(f"original array: {array}")
    
# ravel() -> view
# flatten() -> copy of the original array
    array_2D = np.array([[1,2,3],[4,5,6]])
    print(array_2D.ravel())
    print(array_2D.flatten())
    
    
if __name__ == "__main__":
    ReshapingManipulating()