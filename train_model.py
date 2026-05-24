import warnings

import joblib
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.ensemble import AdaBoostClassifier, BaggingClassifier, RandomForestClassifier, StackingClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder


warnings.filterwarnings("ignore")

FEATURE_COLUMNS = [
    "tau1",
    "tau2",
    "tau3",
    "tau4",
    "p1",
    "p2",
    "p3",
    "p4",
    "g1",
    "g2",
    "g3",
    "g4",
]


def build_model():
    bagged_rf = BaggingClassifier(
        estimator=RandomForestClassifier(n_jobs=1, random_state=0),
        n_estimators=3,
        random_state=0,
        n_jobs=1,
    )
    adaboost = AdaBoostClassifier(n_estimators=5, random_state=0)
    bagged_knn = BaggingClassifier(
        estimator=KNeighborsClassifier(n_neighbors=3),
        n_estimators=5,
        random_state=0,
        n_jobs=1,
    )

    return StackingClassifier(
        estimators=[("BCKNN", bagged_knn), ("adb", adaboost), ("bc", bagged_rf)],
        final_estimator=LGBMClassifier(n_estimators=10, n_jobs=1, random_state=0, verbose=-1),
        n_jobs=1,
    )


def main():
    data = pd.read_csv("Dataset/Data_for_UCI_named.csv")
    X = data[FEATURE_COLUMNS]

    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(data["stabf"])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    model = build_model()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print(f"Test accuracy: {accuracy_score(y_test, y_pred):.4f}")
    print(classification_report(y_test, y_pred, target_names=label_encoder.classes_))

    joblib.dump(model, "model/model_sc.sav")
    print("Saved trained model to model/model_sc.sav")


if __name__ == "__main__":
    main()
