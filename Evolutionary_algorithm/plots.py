import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import wilcoxon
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
            x0 = np.random.uniform(-100, 100, dim)
            evo_results = evolutionary_solver(func, evo_params)

            sgd_results, times = sgd_solver(func, x0, sgd_params)

            min_iterations = min(len(evo_results[dim]), len(sgd_results))
            evo_values = []
            for i in range(min_iterations):
                evo_values.append(evo_results[dim][i])

            sgd_values = []
            for i in range(min_iterations):
                sgd_values.append(sgd_results[i])

            statistics, probability = wilcoxon(evo_values, sgd_values)
            print(f"Wilcoxon's test for {func_name} (dim={dim}): statistics={statistics}, probability={probability})")

            if probability < 0.01:
                print("Big difference between algorithms.")
            else:
                print("Small difference between algorithms.")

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