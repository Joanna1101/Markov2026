## IMPORTS #########################################################################
####################################################################################
import numpy as np
from scipy.linalg import eig, expm
import matplotlib.pyplot as plt
from prettytable import PrettyTable


## GILLESPIE SIMULATION ############################################################
####################################################################################
def gills():
    """
    Runs Gillespie simulation till death
    Outputs: t........(time of death)
             state....(state of death)
    """
    Q = np.array([[-4, 2, 1, 0, 1], [2, -3, 1, 0, 0], [0, 1, -4, 3, 0], [0,0,0,0,0], [0,0,0,0,0]])
    state = 0
    t = 0
    
    while state not in [3,4]:
        state_row = Q[state].copy()
        state_row[state] = 0  
        total = state_row.sum()
        HOLDIT = np.random.exponential(1/total)
        t += HOLDIT
        
        problymove = state_row/total
        state = np.random.choice(np.arange(5), p = problymove) 
        
    return t, state

## SIMULATE ########################################################################
####################################################################################
def simulate():
    QC = np.array([[-4, 2, 1], [2, -3, 1], [0, 1, -4]])
    N = 10000
    exit_times = []
    captureded = []
    frac_lost = 0
    
    # gillespie
    for iteration in range(1, N):
        t, captor = gills()
        exit_times.append(t)
        captureded.append(captor)
    
    # f
    r = np.array([[1, 0, 3]]).T
    f = lambda t: (expm(t*QC)@r)[0]
    
    # looooost my precious is looooooooost in state DDDDD
    lost = np.mean(np.array(captureded)==3)
    
    # lookit my numbers
    table = PrettyTable()
    table.field_names = ["Statistic", "Simulation", "From (a), (b)"]
    table.add_row(["Mean Exit Times", f"{np.mean(exit_times):.5f}", f"{25/26:.5f}"])
    table.add_row(["Standard Deviation", f"{np.std(exit_times):.5f}", f"{np.sqrt(605/676):.5f}"])
    table.add_row(["Fraction Lost", f"{lost:.5f}", f"{7/13:.5f}"])
    print(table)
    
    # Histogrammyyyy
    ts = np.linspace(0, np.max(exit_times), 1000)
    plt.plot(ts, [f(t) for t in ts], color = "deeppink", label = "f(t)")
    plt.hist(exit_times, bins = 30, density = True, color = "mediumslateblue", edgecolor = "indigo", label = "simulation")
    plt.xlabel("Days")
    plt.ylabel("Density")
    plt.title("Exit Times From State A")
    plt.legend()
    plt.tight_layout()
    plt.savefig("HW11_P2c1.png")
    plt.close()
    
    # Eigentime
    eigs, vecs = eig(QC)
    mu1 = np.max(np.real(eigs)) # negative
    eepy = np.array([np.exp(mu1*t) for t in ts])
    so_eepy = np.array([np.mean(exit_times > t) for t in ts])
    
    plt.semilogy(ts, eepy, color = "deeppink", label = "e^mu1 t")
    plt.semilogy(ts, so_eepy, color = "mediumslateblue", label = "P(tau > t)")
    plt.xlabel("Time")
    plt.ylabel("Probability of Survival")
    plt.title("Slow Decay vs Simulated")
    plt.legend()
    plt.tight_layout()
    plt.savefig("HW11_P2c2.png")
    


## MAIN ############################################################################
####################################################################################
if __name__ == "__main__":
    simulate()
