import matplotlib.pyplot as plt
import numpy as np

def plot(results):
    plt.figure(figsize=(10, 6))

    for key in results:
        alpha, strategy = key
        rewards = results[key]

        avg_rewards = []
        window_size = 100
        for i in range(len(rewards) - window_size + 1):
            avg_rewards.append(np.mean(rewards[i:i + window_size]))

        plt.plot(avg_rewards, label=f"Hiperparametr: {alpha} Strategia: {strategy}")


    plt.title("Q-learning")
    plt.xlabel("Liczba iteracji")
    plt.ylabel("Średnia nagroda")
    plt.legend()
    plt.show()