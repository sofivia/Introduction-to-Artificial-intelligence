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
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
        fig.suptitle(f'Comparison of (1+1)-ES and SGD for {func_name}')

        for dim in evo_params.dimensions:
            x0 = np.random.uniform(-100, 100, dim)

            evo_results = evolutionary_solver(func, x0, evo_params)
            sgd_results, times = sgd_solver(func, x0, sgd_params)

            min_iterations = min(len(evo_results), len(sgd_results))
            evo_values = [evo_results[i] for i in range(min_iterations)]
            sgd_values = [sgd_results[i] for i in range(min_iterations)]

            # Wilcoxon's test
            statistics, probability = wilcoxon(evo_values, sgd_values)
            print(f"Wilcoxon's test for {func_name} (dim={dim}): statistics={statistics}, probability={probability}")

            if probability < 0.05:
                if np.median(evo_values) < np.median(sgd_values):
                    print("(1+1)-ES algorithm is more efficient.")
                else:
                    print("SGD algorithm is more efficient.")
            else:
                print("No statistically significant difference between the algorithms.")

            if dim == 10:
                ax1.plot(list(sgd_results.keys()), list(sgd_results.values()), label=f"SGD (dim={dim})", linestyle='--')
                ax1.plot(list(evo_results.keys()), list(evo_results.values()), label=f"(1+1)-ES (dim={dim})")
                ax1.set_yscale('log')
                ax1.set_xlabel('Iteration')
                ax1.set_ylabel('Function value')
                ax1.set_title(f'{func_name} (dim={dim})')
                ax1.legend()
                ax1.grid()
            else:
                ax2.plot(list(sgd_results.keys()), list(sgd_results.values()), label=f"SGD (dim={dim})", linestyle='--')
                ax2.plot(list(evo_results.keys()), list(evo_results.values()), label=f"(1+1)-ES (dim={dim})")
                ax2.set_yscale('log')
                ax2.set_xlabel('Iteration')
                ax2.set_ylabel('Function value')
                ax2.set_title(f'{func_name} (dim={dim})')
                ax2.legend()
                ax2.grid()

        plt.tight_layout() 
        plt.show()

comparison()
