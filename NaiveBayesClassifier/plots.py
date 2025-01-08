import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import roc_curve, auc, accuracy_score
from sklearn.preprocessing import label_binarize
from classifier import NaiveBayesClassifier


def plot_roc_curves(x_test, y_test, classifier, target_names):
    y_test_binarized = label_binarize(y_test, classes=np.unique(y_test))
    plt.figure(figsize=(10, 6))
    for i in range(len(target_names)):
        cls = target_names[i]
        y_score = classifier.predict_prob(x_test)[:, i]
        y_score_min = y_score.min()
        y_score_max = y_score.max()
        y_score = (y_score - y_score_min) / (y_score_max - y_score_min + 1e-9)
        fpr, tpr, _ = roc_curve(y_test_binarized[:, i], y_score)
        fpr = np.concatenate(([0], fpr, [1]))
        tpr = np.concatenate(([0], tpr, [1]))

        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, label=f"{cls} (AUC = {roc_auc:.2f})")

    plt.plot([0, 1], [0, 1], linestyle='--', color='gray', label='Klasyfikator losowy')
    plt.xlabel('Odsetek fałszywie pozytywnych wyników')
    plt.ylabel('Odsetek prawdziwie pozytywnych wyników')
    plt.title('Krzywe ROC dla każdej klasy')
    plt.legend(loc='lower right')
    plt.show()


def accuracy_vs_num_features(x_train, x_test, y_train, y_test, classifier):
    accuracies = []
    num_features = x_train.shape[1]
    for i in range(1, num_features + 1):
        selected_features = x_train.columns[:i]
        classifier.fit(x_train[selected_features], y_train)
        y_pred = classifier.predict(x_test[selected_features])

        accuracy = accuracy_score(y_test, y_pred)
        accuracies.append(accuracy)

    plt.figure(figsize=(10, 6))
    plt.plot(range(1, num_features + 1), accuracies, marker='o')
    plt.xlabel('Liczba cech')
    plt.ylabel('Dokładność')
    plt.title('Dokładność w zależności od liczby cech')
    plt.grid()
    plt.show()


def priors(x_train, x_test, y_train, target_names):
    apriori_distributions = {
        "Domyślny": np.array([1/2, 1/2, 1/2]),
        "Jednorodny": np.array([0.6, 0.4, 0.2]),
        "Warunkowy": np.array([0.2, 0.6, 0.4])}

    width = 0.2
    plt.figure(figsize=(10, 6))
    for i, (label, priors) in enumerate(apriori_distributions.items()):
        classifier = NaiveBayesClassifier()
        classifier.fit(x_train, y_train, priors=priors)
        y_pred = classifier.predict(x_test)
        class_counts = pd.Series(y_pred).value_counts(normalize=True)
        counts_ordered = []
        for cls in target_names:
            count = class_counts.get(cls)
            counts_ordered.append(count)

        x_positions = np.arange(len(target_names)) + i * width
        plt.bar(x_positions, counts_ordered, width=width, label=f"{label} priorytet")

    plt.xticks(np.arange(len(target_names)) + width, target_names)
    plt.xlabel('Klasy')
    plt.ylabel('Proporcja predykcji')
    plt.title('Rozkład predykcji w zależności od priorytetów')
    plt.legend()
    plt.show()
