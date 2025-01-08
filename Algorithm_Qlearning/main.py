from algorithm import evaluation
from plots import plot

if __name__ == "__main__":
    results = evaluation(learning_rates=[0.1, 0.3, 0.5, 0.7], iterations=4000)
    plot(results)