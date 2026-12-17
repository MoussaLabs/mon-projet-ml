"""Entraînement du modèle.

Usage : python -m src.models.train
"""
import joblib
import yaml
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from src.data.load_data import load_csv, split_data


def main(config_path: str = "configs/config.yaml") -> None:
    with open(config_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    df = load_csv(cfg["data"]["raw_path"])
    X_train, X_test, y_train, y_test = split_data(
        df,
        cfg["data"]["target"],
        cfg["data"]["test_size"],
        cfg["data"]["random_state"],
    )

    model = RandomForestClassifier(
        n_estimators=cfg["model"]["n_estimators"],
        max_depth=cfg["model"]["max_depth"],
        random_state=cfg["data"]["random_state"],
    )
    model.fit(X_train, y_train)

    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"Accuracy : {acc:.4f}")

    joblib.dump(model, cfg["model"]["output_path"])
    print(f"Modèle sauvegardé dans {cfg['model']['output_path']}")


if __name__ == "__main__":
    main()
