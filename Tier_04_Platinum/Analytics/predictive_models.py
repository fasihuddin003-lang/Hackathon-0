import numpy as np
from sklearn.linear_model import LinearRegression

class PredictiveModel:
    def __init__(self):
        self.model = LinearRegression()

    def train(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)

    def forecast_trend(self, historical_data, steps=5):
        X = np.arange(len(historical_data)).reshape(-1, 1)
        y = np.array(historical_data)
        self.train(X, y)
        future_X = np.arange(len(historical_data), len(historical_data) + steps).reshape(-1, 1)
        return self.predict(future_X)
