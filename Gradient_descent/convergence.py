import numpy as np
import matplotlib.pyplot as plt
from cec2017.functions import f3, f12
from quadratic_function import quadratic_function
from gradient import solver, SolverParams

def convergence():

    step_sizes = [1e-11, 1e-10, 1e-9]
    n = 10
    x0 = np.random.uniform(-100, 100, n)

    functions = {
        "Quadratic Function": quadratic_function,
        "Rastrigin Function": f3,
        "Rosenbrock Function": f12
    }

    for func_name, func in functions.items():
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        for step_size in step_sizes:
            params = SolverParams(step_size, max_iterations=50, tolerance=1e-8)
            result, times = solver(func, x0, params)

            # Wykres 1 - wartość funkcji celu od liczby iteracji
            ax1.plot(list(result.keys()), list(result.values()), label=f'alpha = {step_size}', marker='o')
            ax1.set_yscale('log')
            ax1.set_title(f'{func_name} - Wartość funkcji celu')
            ax1.set_xlabel('Liczba iteracji')
            ax1.set_ylabel('Wartość funkcji celu')
            ax1.grid()
            ax1.legend()

            # Wykres 2 - czas obliczeń od liczby iteracji
            ax2.plot(range(1, len(times) + 1), times, label=f'alpha = {step_size}', marker='o')
            ax2.set_title(f'{func_name} - Czas obliczeń na iterację')
            ax2.set_xlabel('Liczba iteracji')
            ax2.set_ylabel('Czas obliczeń (s)')
            ax2.grid()
            ax2.legend()

        plt.tight_layout()
        plt.show()

convergence()