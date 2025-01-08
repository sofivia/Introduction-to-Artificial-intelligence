import numpy as np

def gaussian_prob(x, mean, std):
    if std == 0:
        return 0
    exponent = np.exp(-((x - mean) ** 2) / (2 * (std ** 2)))
    return (1 / (np.sqrt(2 * np.pi) * std)) * exponent


class NaiveBayesClassifier:
    def __init__(self):
        self.class_priors = {}
        self.feature_stats = {}

    def fit(self, x, y, priors=None):
        y = y.astype(str)
        self.classes = np.unique(y)

        for c in self.classes:
            samples_in_class = x[y == c]
            self.feature_stats[c] = {
                "mean": samples_in_class.mean(axis=0).to_numpy(),
                "std": samples_in_class.std(axis=0).to_numpy()}

        if priors is not None:
            self.class_priors = dict(zip(self.classes, priors))
        else:
            class_priors = {}
            total_samples = len(x)
            for c in self.classes:
                num_samples_in_class = len(x[y == c])
                prior = num_samples_in_class / total_samples
                class_priors[c] = prior
            self.class_priors = class_priors

    def predict_prob(self, x):
        prior_weight = 5
        probs = []

        for i in range(len(x)):
            sample = x.iloc[i].to_numpy()
            class_probs = {}
            for c in self.classes:
                if self.class_priors[c] > 0:
                    prior = np.log(self.class_priors[c]) * prior_weight
                else:
                    prior = -np.inf
                likelihood = 0
                for j in range(len(sample)):
                    feature_prob = gaussian_prob(sample[j], self.feature_stats[c]["mean"][j], self.feature_stats[c]["std"][j])
                    if feature_prob == 0:
                        likelihood += -np.inf
                    else:
                        likelihood += np.log(feature_prob)
                class_probs[c] = prior + likelihood

            total_prob = sum(np.exp(list(class_probs.values())))
            prob_vector = []
            for c in self.classes:
                if total_prob > 0:
                    prob = np.exp(class_probs[c]) / total_prob
                else:
                    prob = 0
                prob_vector.append(prob)
            probs.append(prob_vector)
        return np.array(probs)

    def predict(self, x):
        probs = self.predict_prob(x)
        predicted_indices = []
        for i in range(len(probs)):
            predicted_indices.append(np.argmax(probs[i]))
        predicted_classes = []
        for idx in predicted_indices:
            predicted_classes.append(self.classes[idx])
        return np.array(predicted_classes)
