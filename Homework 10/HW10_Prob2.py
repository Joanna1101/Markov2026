## IMPORTS ###############################################################
##########################################################################
import numpy as np
import matplotlib.pyplot as plt
from math import factorial


## GILLESPIE SIMULATION ##################################################
##########################################################################
def gill(T, lam, mu):
    """
    Runs Gillespie simulation for T steps
    Inputs:  T........(int) number of hour steps to run
             lam......(int) birth rate
             mu.......(int) death rate/n
    Outputs: times....(list) time spent in each state
             Xt.......(list) history (what state chain was in each hour)
             n........(float) final time
    """
    Xt = [0]
    times = []
    state = 0
    n = 0
    
    while n < T:
        # Wait to move
        rate = lam + state*mu
        wait = np.random.exponential(1/rate)
        n += wait
        if n > T: break
        
        # Update times
        if len(times) < state+1:
            times.append(wait)
        else: 
            times[state] += wait
        
        # Update state
        U = np.random.uniform()
        if U < lam/(lam+state*mu):
            state += 1
        else:
            if state != 0: state -=1      
        
        Xt.append(state)
        
    return times, Xt, n
    
def pi(n, rho):
    """
    Lil stationary distribution helper
    """
    return (1/factorial(n))*rho**n*np.exp(-rho)
    
def prob2():
    """
    Does the problem stuff
    """
    # Simulate for 500 hours
    T = 500
    lam = 12
    mu = 3
    times, Xt, tfinal = gill(T, lam, mu)
    
    # Comparison with Poisson(4)
    states = np.arange(len(times))
    fracs = np.array(times)/tfinal
    poissons = []
    for state in states:
        long_frac = pi(state, lam/mu)
        poissons.append(long_frac)
        
    # Largest difference
    diffs = fracs - poissons
    print(f"Largest Difference = {np.max(diffs)} at state {np.argmax(diffs)}")
        
    plt.bar(states, fracs, width = 0.8, edgecolor = "firebrick", facecolor = "lightsalmon", label = "Simulation")
    plt.bar(states, poissons, width = 0.5, edgecolor = "darkkhaki", facecolor = "lightgoldenrodyellow", label = "Poisson(4)")
    plt.plot(np.argmax(diffs+0.1), poissons[np.argmax(diffs)], '*', ms = 5, color = "lightseagreen", label = f"Difference = {np.max(diffs):.3f}") 
    plt.xlabel("States")
    plt.ylabel("Fraction of Time Spent")
    plt.title("Simulation vs Long Run Probabilities.")
    plt.legend()
    plt.tight_layout()
    plt.savefig("HW10_P2.png")
    plt.close()
    
    # Time average of X_t against rho
    xt_avg = np.sum(states*np.array(times))/tfinal
    rho = lam/mu
    print(f"Time Average of Xt = {xt_avg:.5f}")
    print(f"Rho = {rho}")
    
## MAIN ##################################################################
##########################################################################
if __name__ == "__main__":
    prob2()
