import matplotlib.pyplot as plt
from algorithm import EvolutionParams, solver
from cec2017.functions import f3, f7
from quadratic_function import quadratic_function

params = EvolutionParams()

functions = {
    "Quadratic Function": quadratic_function,
    "Function f3": f3,
    "Function f7": f7
}

for name, function in functions.items():
    results = solver(function, params)

    # porównanie z algorytmem SGD
    # sgd = {10: [], 30: []}
    # .....

    plt.figure(figsize=(12, 6))

    for dim in params.dimensions:
        # Plot (1+1)-ES
        x = list(results[dim].keys()) 
        y = []
        for value in results[dim].values():
            y.append(value)  

        plt.plot(x, y, label=f"(1+1)-ES (dim={dim})")

        # Plot SGD 

    plt.yscale('log')
    plt.xlabel('Iteration')
    plt.ylabel('Function value')
    plt.title(f'{name}')
    plt.legend()
    plt.grid()
    plt.show()
