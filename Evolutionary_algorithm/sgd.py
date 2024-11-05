import numpy as np
import time
from scipy.optimize import approx_fprime
from dataclasses import dataclass
from typing import Callable, Dict, List, Tuple

@dataclass
class SolverParams:
    step_size: float = 1e-3
    max_iterations: int = 500
    tolerance: float = 1e-8

def numerical_gradient(f: Callable[[np.ndarray], float], x: np.ndarray) -> np.ndarray:
    epsilon = np.sqrt(np.finfo(float).eps)
    return approx_fprime(x, f, epsilon)

def sgd_solver(f: Callable[[np.ndarray], float], x0: np.ndarray, params: SolverParams) -> Tuple[Dict[int, float], List[float]]:
    x = x0 
    result = {}
    times = []
    f_value_x0 = f(x)
    result[0] = f_value_x0

    for i in range(params.max_iterations):
        start_iter_time = time.time()  
        grad_value = numerical_gradient(f, x)
        x = x - params.step_size * grad_value 
        f_value = f(x)

        x = np.clip(x, -100, 100)

        iter_time = time.time() - start_iter_time 
        times.append(iter_time)
        result[i + 1] = f_value

        # Warunek stopu
        if np.linalg.norm(grad_value) < params.tolerance or abs(result[i + 1] - result[i]) < params.tolerance:
            print(f'Zbieżność osiągnięta po {i + 1} iteracjach.')
            break

    return result, times