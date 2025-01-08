import gym
import numpy as np


def q_learning(env, iterations, epsilon_decay, min_epsilon, param):
    gamma=0.99
    epsilon=1.0

    q_table = np.zeros((env.observation_space.n, env.action_space.n))
    rewards = []

    for _ in range(iterations):
        state = env.reset()
        if isinstance(state, tuple):
            state = state[0]
        state = int(state)

        done = False
        total_reward = 0

        while not done:
            if np.random.random() < epsilon:
                action = env.action_space.sample()
            else:
                action = int(np.argmax(q_table[state]))

            next_state, reward, done, time_limit_reached, _ = env.step(action)

            if isinstance(next_state, tuple):
                next_state = next_state[0]
            next_state = int(next_state)

            old_value = q_table[state, action]
            next_max = np.max(q_table[next_state])
            q_table[state, action] = old_value + param * (reward + gamma * next_max - old_value)

            state = next_state
            total_reward += reward

            done = done or time_limit_reached

        rewards.append(total_reward)
        epsilon = max(min_epsilon, epsilon * epsilon_decay)

    return rewards


def evaluation(learning_rates, iterations):
    # Ocena Q-learning dla różnych współczynników uczenia i strategii
    taxi = gym.make("Taxi-v3")
    strategies = ["epsilon_decay", "fixed_epsilon"]
    results = {}

    for param in learning_rates:
        for strategy in strategies:
            if strategy == "epsilon_decay":
                epsilon_decay = 0.99
                min_epsilon = 0.1
            else:
                epsilon_decay = 1.0
                min_epsilon = 0.1

            rewards = q_learning(taxi, iterations=iterations, param=param, epsilon_decay=epsilon_decay, min_epsilon=min_epsilon)
            results[(param, strategy)] = rewards

    taxi.close()
    return results

