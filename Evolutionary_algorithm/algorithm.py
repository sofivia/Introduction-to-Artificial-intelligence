import numpy as np
from typing import Callable, Dict, List
from dataclasses import dataclass
from math import sqrt

@dataclass
class EvolutionParams:
    step_size: float = 1e-3
    alpha: float = 1.25
    min_success: float = 0.2
    max_iterations: int = 500
    dimensions: List[int] = (10, 30)
    num_realizations: int = 5

def evolutionary_solver(f: Callable[[np.ndarray], float], x0: np.ndarray, params: EvolutionParams) -> Dict[int, float]:

    results = {}
    for i in range(params.max_iterations + 1):
        results[i] = []

    for _ in range(params.num_realizations):
        x = x0
        success = 0
        realization_results = {0: f(x)}

        for iteration in range(1, params.max_iterations + 1):
            successor = x + params.step_size * np.random.normal(0, 1, x.shape)
            if f(successor) < f(x):
                x = successor
                success += 1 / params.max_iterations
                params.step_size *= params.alpha 
            elif f(successor) >= f(x) or success < params.min_success:
                params.step_size /= sqrt(params.alpha) 

            realization_results[iteration] = f(x)

        for iteration, value in realization_results.items():
            results[iteration].append(value)

    avg_results = {}
    for iter, val in results.items():
        avg_results[iter] = np.mean(val)
    
    return avg_results
