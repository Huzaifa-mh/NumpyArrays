import numpy as np

def practice():
    
    #delivery time sceanrio to compare the delivery time of 2 routes in minutes.
    route_A = np.array([30, 32, 31, 29, 30, 31, 33])
    route_B = np.array([25, 38, 20, 40, 23, 41, 27]) 
    
    # Mean delivery time
    mean_A = np.mean(route_A)
    mean_B = np.mean(route_B)
    
    #Minimum delivery time
    min_A = np.min(route_A)
    min_B = np.min(route_B)
    
    #Maximum delivery time
    max_A = np.max(route_A)
    max_B = np.max(route_B)
    
    #Variance
    var_A = np.var(route_A)
    var_B = np.var(route_B)
    
    #Standard Deviation
    std_A = np.std(route_A)
    std_B = np.std(route_B)
    
    
    #Results
    print(f"The mean delivery time of route A is {mean_A} with a minimum and maximum devlivery time {min_A} and {max_A}, the variance is {var_A}, and the standard deviation is {std_A}")
    print(f"The mean delivery time of route B is {mean_B} with a minimum and maximum devlivery time {min_B} and {max_B}, the variance is {var_B}, and the standard deviation is {std_B}")
    
    
    array =  np.array([10.25, 20.5, 30, 40, 79, 1.01])
    print(f"Type = {array.dtype}")
    
if __name__ == "__main__":
    practice()