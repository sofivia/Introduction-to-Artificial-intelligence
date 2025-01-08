from sklearn.model_selection import train_test_split
from ucimlrepo import fetch_ucirepo
import pandas as pd
from plots import NaiveBayesClassifier, np, plot_roc_curves, accuracy_vs_num_features, priors

def fetch_data():
    iris = fetch_ucirepo(id=53)
    x = pd.DataFrame(iris.data.features)
    y = iris.data.targets.iloc[:, 0].astype(str)
    target_names = ["Iris-setosa", "Iris-versicolor", "Iris-virginica"]
    return x, y, target_names

def main():
    x, y, target_names = fetch_data()
    x_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42, stratify=y)

    nb_classifier = NaiveBayesClassifier()
    nb_classifier.fit(x_train, y_train)
    y_pred = nb_classifier.predict(X_test)
    y_test = np.ravel(y_test)
    y_pred = np.ravel(y_pred)

    plot_roc_curves(X_test, y_test, nb_classifier, target_names)
    accuracy_vs_num_features(x_train, X_test, y_train, y_test, nb_classifier)
    priors(x_train, X_test, y_train, target_names)

if __name__ == "__main__":
    main()