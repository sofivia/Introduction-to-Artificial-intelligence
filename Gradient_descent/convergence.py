import numpy as np
import matplotlib.pyplot as plt
from cec2017.functions import f3, f12
from quadratic_function import quadratic_function
from gradient import solver, SolverParams

def convergence():

    step_sizes = [1e-10, 1e-9, 1e-8]
    n = 10
    x0 = np.random.uniform(-100, 100, n)

    functions = {
        "Quadratic Function": quadratic_function,
        "Function f3": f3,
        "Function f12": f12
    }

    for func_name, func in functions.items():
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        for step_size in step_sizes:
            params = SolverParams(step_size, max_iterations=500, tolerance=1e-8)
            result, times = solver(func, x0, params)

            # Wykres 1 - wartość funkcji celu od liczby iteracji
            ax1.plot(list(result.keys()), list(result.values()), label=f'alpha = {step_size}')
            ax1.set_yscale('log')
            ax1.set_title(f'{func_name} - Function value')
            ax1.set_xlabel('Iteration number')
            ax1.set_ylabel('Function value')
            ax1.grid()
            ax1.legend()

            # Wykres 2 - czas obliczeń od liczby iteracji
            ax2.plot(range(1, len(times) + 1), times, label=f'alpha = {step_size}')
            ax2.set_title(f'{func_name} - Calculation time per iteration')
            ax2.set_xlabel('Iteration number')
            ax2.set_ylabel('Calculation time(s)')
            ax2.grid()
            ax2.legend()

        plt.tight_layout()
        plt.show()

convergence()