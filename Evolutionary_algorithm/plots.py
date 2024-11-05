import matplotlib.pyplot as plt
import numpy as np
from algorithm import EvolutionParams, evolutionary_solver
from sgd import SolverParams, sgd_solver
from cec2017.functions import f3, f7
from quadratic_function import quadratic_function

def comparison():
    functions = {
        "Quadratic Function": quadratic_function,
        "Function f3": f3,
        "Function f7": f7
    }

    evo_params = EvolutionParams()
    sgd_params = SolverParams()

    for func_name, func in functions.items():
        plt.figure(figsize=(12, 6))
        
        for dim in evo_params.dimensions:
            evo_results = evolutionary_solver(func, evo_params)

            x0 = np.random.uniform(-100, 100, dim)
            sgd_results, times = sgd_solver(func, x0, sgd_params)

            plt.plot(list(evo_results[dim].keys()), list(evo_results[dim].values()), label=f"(1+1)-ES (dim={dim})")

            plt.plot(list(sgd_results.keys()), list(sgd_results.values()), label=f"SGD (dim={dim})", linestyle='--')

        plt.yscale('log')
        plt.xlabel('Iteration')
        plt.ylabel('Function value')
        plt.title(f'{func_name}')
        plt.legend()
        plt.grid()
        plt.show()

comparison()