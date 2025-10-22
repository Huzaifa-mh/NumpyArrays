import numpy as np

def MathoperationNumpy():   
    # arr = np.array([10, 20, 30])
    # print(arr + 5)
    # ham koi beh operation perform ker sakte ha numpy ke array me hame loop use kerne ke need nhi ha. numpy automatically sab element hu access ker ke
    # update ker de ga
    # print(arr)
    
    
    #----Aggregation Function
    array = np.array([10, 20, 30, 40])
    # print(f"Sum of the array = {np.sum(array)}")
    # print(f"Mean of the array = {np.mean(array)}")
    # print(f"Minimum of the array = {np.min(array)}")
    # print(f"Maximum of the array = {np.max(array)}")
    # print(f"Variance of the array = {np.var(array)}")
    # print(f"Standard Deviation of the array = {np.std(array)}")
    # print(f"product of the array = {np.prod(array)}")
    # print(f"Cummulative product of the array = {np.cumprod(array)}")
    # print(f"Cummulative sum of the array = {np.cumsum(array)}")
    
    # Practice for a scenario in which i have given the average daily temperature of 2 cities for 1 week
    cityA_temp = np.array([30, 32, 31, 29, 30, 31, 32])
    cityB_temp = np.array([28, 35, 26, 33, 25, 36, 27])
    
    # Mean of the temperature for both cities:
    Mean_cityA = np.mean(cityA_temp)
    Mean_cityB = np.mean(cityB_temp)
    
    # Variance of the temperature
    Var_cityA = np.var(cityA_temp)
    Var_cityB = np.var(cityB_temp)
    
    # Standard Deviation
    Std_cityA = np.std(cityA_temp)
    Std_cityB = np.std(cityB_temp)
    
    print(f"The mean temperature of city A is {Mean_cityA} withe the minimum temp = {np.min(cityA_temp)} and maximum temp = {np.max(cityA_temp)}, the variance is {Var_cityA}, and the standard deviation is {Std_cityA}")
    print(f"The mean temperature of city B is {Mean_cityB} with the minimum temp = {np.min(cityB_temp)} and maximum temp = {np.max(cityB_temp)}, the variance is {Var_cityB}, and the standard deviation is {Std_cityB}")
    
if __name__ == "__main__":                                                                                      
    MathoperationNumpy()