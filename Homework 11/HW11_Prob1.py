## IMPORTS #########################################################################
####################################################################################
import numpy as np
import matplotlib.pyplot as plt



## MAIN ############################################################################
####################################################################################
if __name__ == "__main__": 
    beta = 0.5
    time = 0.0
    times = []   
    for i in range(1, 10):
        time += 1/(i*beta)
        times.append(time)
        
    print(f"E[T_10] = {time}")
    
    time2 = 0.0
    var2 = 0.0
    times2 = []  
    vars2 = [] 
    for i in range(1, 100):
        time2 += 1/(i*beta)
        var2 += 1/(i*beta)**2
        times2.append(time2)
        vars2.append(var2)
        
    print(f"E[T_100] = {time2}")
    
    ns = np.arange(1,10)
    n2s = np.arange(1,100)
    
    plt.plot(n2s, vars2, marker = 'o', markersize = 2, color = "pink", label = "Var[T_100]")
    plt.plot(n2s, times2, color = "mediumslateblue", label = "E[T_100]")
    plt.plot(ns, times, marker = 'o', markersize = 2, color = "hotpink", label = "E[T_10]")
    plt.axhline(2*np.log(100), linestyle = ':', color = "royalblue", label = "2ln(100)")
    plt.xlabel("State n")
    plt.ylabel("Expected time to reach state n")
    plt.title(f"E[T_100] surpasses 2ln(100) by {time2-2*np.log(100):.2f}")
    plt.legend()
    plt.tight_layout()
    plt.savefig("HW11_P1.png")
    plt.close()