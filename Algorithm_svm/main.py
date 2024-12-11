from svm import load_data, split_data, train_svm
from plots import plot_roc, plot_C
import pandas as pd


def main():
    x, y = load_data()
    x_train, x_test, y_train, y_test = split_data(x, y)

    params = {
        "C": [0.1, 1, 10],
        "gamma": ["scale", "auto"]}

    linear_svm, linear_grid = train_svm(x_train, y_train, params, kernel="linear")

    rbf_svm, rbf_grid = train_svm(x_train, y_train, params, kernel="rbf")

    lin_result = pd.DataFrame(linear_grid.cv_results_)
    rbf_result = pd.DataFrame(rbf_grid.cv_results_)

    plot_roc(
        [linear_svm, rbf_svm],
        x_test,
        y_test,
        ["Linear Kernel", "RBF Kernel"])
    plot_C(lin_result, rbf_result)


if __name__ == "__main__":
    main()
