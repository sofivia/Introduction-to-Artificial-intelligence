import numpy as np
from cvxopt import matrix, solvers
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from ucimlrepo import fetch_ucirepo

def load_data():
    dataset = fetch_ucirepo(id=186)
    x = dataset.data.features
    y = (dataset.data.targets >= 7).astype(int).values.ravel()
    y = np.where(y == 0, -1, 1)
    return x, y

def split_data(x, y, test_size=0.3, random_state=42):
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=test_size, random_state=random_state, stratify=y)
    scaler = StandardScaler()
    x_train = scaler.fit_transform(x_train)
    x_test = scaler.transform(x_test)
    return x_train, x_test, y_train, y_test

def linear_kernel(X1, X2):
    return np.dot(X1, X2.T)

def rbf_kernel(X1, X2, gamma):
    sq_dists = np.sum((X1[:, np.newaxis] - X2) ** 2, axis=2)
    return np.exp(-gamma * sq_dists)

class SVM:
    def __init__(self, C=1.0, kernel="linear", gamma="scale"):
        self.C = C
        self.kernel_type = kernel
        self.gamma = gamma
        self.w = None
        self.b = None
        solvers.options['show_progress'] = False

    def compute_kernel(self, X1, X2):
        if self.kernel_type == "linear":
            return linear_kernel(X1, X2)
        elif self.kernel_type == "rbf":
            gamma_value = 1 / X1.shape[1] if self.gamma == "scale" else float(self.gamma)
            return rbf_kernel(X1, X2, gamma_value)

    def fit(self, X, y):
        n_samples, n_features = X.shape
        K = self.compute_kernel(X, X)

        P = matrix(np.outer(y, y) * K)
        q = matrix(-np.ones(n_samples))
        G = matrix(np.vstack([-np.eye(n_samples), np.eye(n_samples)]))
        h = matrix(np.hstack([np.zeros(n_samples), np.ones(n_samples) * self.C]))
        A = matrix(y.astype('double'), (1, n_samples))
        b = matrix(0.0)

        sol = solvers.qp(P, q, G, h, A, b)
        alphas = np.ravel(sol['x'])
        
        threshold = 1e-5
        sv = alphas > threshold
        self.alphas = alphas[sv]
        self.support_vectors = X[sv]
        self.support_labels = y[sv]

        K_sv = self.compute_kernel(self.support_vectors, self.support_vectors)
        self.b = np.mean(
            self.support_labels - np.sum(self.alphas[:, None] * self.support_labels[:, None] * K_sv, axis=0)
        )

        if self.kernel_type == "linear":
            self.w = np.sum(self.alphas[:, None] * self.support_labels[:, None] * self.support_vectors, axis=0)

    def decision_function(self, X):
        if self.kernel_type == "linear":
            return np.dot(X, self.w) + self.b
        else:
            K = self.compute_kernel(X, self.support_vectors)
            return np.sum(self.alphas * self.support_labels * K, axis=1) + self.b

    def predict(self, X):
        return np.sign(self.decision_function(X))

def train_svm(X_train, y_train, param_grid, kernel):
    results = []
    best_model = None
    best_accuracy = 0

    for C in param_grid["C"]:
        for gamma in param_grid.get("gamma", ["scale"]):
            if gamma == "scale":
                gamma_value = 1 / (X_train.shape[1] * np.var(X_train))
            elif gamma == "auto":
                gamma_value = 1 / X_train.shape[0]
            else:
                gamma_value = float(gamma)

            model = SVM(C=C, kernel=kernel, gamma=gamma_value)
            model.fit(X_train, y_train)

            acc = np.mean(model.predict(X_train) == y_train)
            results.append((C, gamma, acc))

            if acc > best_accuracy:
                best_accuracy = acc
                best_model = model

    return best_model, results
