"""Predict a single example with a fitted model."""

import pandas as pd

from .load_data import FEATURES


def predict(model, values):
    """Attach the training column names to one row of measurements."""
    sample = pd.DataFrame([values], columns=FEATURES)
    return model.predict(sample)[0]
