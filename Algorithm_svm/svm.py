from ucimlrepo import fetch_ucirepo
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

def load_data():
    dataset = fetch_ucirepo(id=186)
    x = dataset.data.features
    y = (dataset.data.targets >= 7).astype(int).values.ravel()
    return x, y


def split_data(x, y, test_size=0.3, random_state=42):
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=test_size, random_state=random_state, stratify=y)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(x_train)
    X_test_scaled = scaler.transform(x_test)
    return X_train_scaled, X_test_scaled, y_train, y_test


def train_svm(X_train, y_train, param_grid, kernel):
    svm = SVC(kernel=kernel, random_state=42)
    grid_search = GridSearchCV(svm, param_grid, cv=3, scoring='accuracy')
    grid_search.fit(X_train, y_train)
    return grid_search.best_estimator_, grid_search
