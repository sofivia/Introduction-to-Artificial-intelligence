import numpy as np
import matplotlib.pyplot as plt
import time
from scipy.optimize import approx_fprime
from cec2017.functions import f3, f12

def numerical_gradient(f, x):
    epsilon = np.sqrt(np.finfo(float).eps)
    return approx_fprime(x, f, epsilon)

def solver(f, x0, step_size=1, max_iterations=100, tolerance=1e-10, verbose=False):
    x = x0 
    result = {}
    f_value_x0 = f(x)
    result[0] = f_value_x0

    for i in range(max_iterations):
        start_iter_time = time.time() 
        grad_value = grad_value = numerical_gradient(f, x)
        x = x - step_size * grad_value 
        f_value = f(x)

        x = np.clip(x, -100, 100)

        iter_time = time.time() - start_iter_time
        result[i+1] = f_value

        # #warunek stopu
        # if np.linalg.norm(grad_value) < tolerance or abs(result[i+1] - result[i]) < tolerance:
        #     if verbose:
        #         print(f'Zbieżność osiągnięta po {i} iteracjach.')
        #     break

    return result

def quadratic_function(x):
    return sum(x**2)

def convergence():

    step_sizes = [0.0001, 0.001, 0.01]
    n = 10
    x0 = np.random.uniform(-100, 100, n)

    functions = {
        "Quadratic Function": quadratic_function,
        "Rastrigin Function": f3,
        "Rosenbrock Function": f12
    }

    for func_name, func in functions.items():
        plt.figure(figsize=(12, 6)) 
        for step_size in step_sizes:
            result = solver(func, x0, step_size, max_iterations=50, tolerance=1e-6)
            plt.plot(list(result.keys()), list(result.values()), label=f'alpha = {step_size}')
        
        plt.yscale('log')
        plt.title(f'{func_name}')
        plt.xlabel('Iteration number')
        plt.ylabel('Function value')
        plt.legend()
        plt.grid()
        plt.show()

convergence()
