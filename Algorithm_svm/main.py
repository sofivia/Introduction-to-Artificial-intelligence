from svm import load_data, split_data, train_svm
from plots import plot_roc, plot_C
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.utils import resample

def main():
    x, y = load_data()
    x_train, x_test, y_train, y_test = split_data(x, y)

    x_train, y_train = resample(x_train, y_train, n_samples=500, random_state=42)

    scaler = StandardScaler()
    x_train = scaler.fit_transform(x_train)
    x_test = scaler.transform(x_test)

    params = {"C": [0.1, 1, 10], "gamma": ["scale", "auto"]}

    linear_svm, linear_results = train_svm(x_train, y_train, params, kernel="linear")

    rbf_svm, rbf_results = train_svm(x_train, y_train, params, kernel="rbf")

    lin_result_df = pd.DataFrame(linear_results, columns=["C", "gamma", "accuracy"])
    rbf_result_df = pd.DataFrame(rbf_results, columns=["C", "gamma", "accuracy"])

    plot_roc([linear_svm, rbf_svm], x_test, y_test, ["Linear Kernel", "RBF Kernel"])

    plot_C(lin_result_df, rbf_result_df)

if __name__ == "__main__":
    main()
