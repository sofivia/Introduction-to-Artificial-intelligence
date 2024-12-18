import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc

def plot_roc(functions, x_test, y_test, func_names):
    plt.figure(figsize=(10, 6))
    for func, name in zip(functions, func_names):
        y_pred_prob = func.decision_function(x_test)
        fpr, tpr, _ = roc_curve(y_test, y_pred_prob)
        roc_auc = auc(fpr, tpr)
        plt.plot(fpr, tpr, label=f"{name} (AUC = {roc_auc:.2f})")
    plt.plot([0, 1], [0, 1], color="gray", linestyle="--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("Linear and RBF Kernels")
    plt.legend(loc="lower right")
    plt.show()


def plot_C(lin_result, rbf_result):
    plt.figure(figsize=(10, 6))

    lin_result_adjusted = lin_result.copy()
    lin_result_adjusted["accuracy"] += 0.0001 * np.arange(len(lin_result["accuracy"]))

    plt.plot(
        lin_result_adjusted["C"],
        lin_result_adjusted["accuracy"],
        marker="o",
        linestyle="--",
        linewidth=2,
        label="Linear Kernel"
    )

    scaled = rbf_result[rbf_result["gamma"] == "scale"]
    plt.plot(
        scaled["C"],
        scaled["accuracy"],
        marker="o",
        linewidth=2,
        label="RBF Kernel (gamma=scale)"
    )

    auto = rbf_result[rbf_result["gamma"] == "auto"]
    plt.plot(
        auto["C"],
        auto["accuracy"],
        marker="o",
        linewidth=2,
        label="RBF Kernel (gamma=auto)"
    )

    plt.xscale("log")
    plt.xlabel("Parameter C")
    plt.ylabel("Accuracy")
    plt.title("Linear and RBF Kernels")
    plt.legend()
    plt.grid()
    plt.show()
