import numpy as np
from typing import Callable, Dict, List
from dataclasses import dataclass
from math import sqrt
# from quadratic_function import quadratic_function

@dataclass
class EvolutionParams:
    step_size: float = 0.1
    alpha: float = 1.25
    min_success: float = 0.2
    max_iterations: int = 500
    dimensions: List[int] = (10, 30) 

def solver(f: Callable[[np.ndarray], float], params: EvolutionParams) -> Dict[int, List[float]]:
    results = {}  
    for dim in params.dimensions:
        results[dim] = {} 

    for dim in params.dimensions:
        x = np.random.uniform(-100, 100, dim)
        success = 0
        results[dim][0] = f(x)

        for iteration in range(1, params.max_iterations + 1):
            successor = x + params.step_size * np.random.normal(0, 1, dim)
            if f(successor) < f(x):
                x = successor
                success += 1 / params.max_iterations
                params.step_size *= params.alpha 
            elif f(successor) >= f(x) or success < params.min_success:
                params.step_size /= sqrt(params.alpha) 

            results[dim][iteration] = f(x)

    return results

# params = EvolutionParams()
# results = solver(quadratic_function, params)
# print(results)
