from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

_FEATURES = ["AT", "V", "AP", "RH"]
_TARGET = "PE"
_DATA_PATH = Path(__file__).parent.parent / "data" / "Folds5x2.csv"

_df = pd.read_csv(_DATA_PATH)
_model = RandomForestRegressor(n_estimators=100, random_state=42)
_model.fit(_df[_FEATURES], _df[_TARGET])


def predict(AT: float, V: float, AP: float, RH: float) -> dict:
    X = np.array([[AT, V, AP, RH]])
    tree_preds = np.array([tree.predict(X)[0] for tree in _model.estimators_])
    return {
        "prediction": float(_model.predict(X)[0]),
        "lower": float(np.percentile(tree_preds, 5)),
        "upper": float(np.percentile(tree_preds, 95)),
    }
