import random
import numpy as np
from sklearn.linear_model import LinearRegression


class ForexPredictor:
    """Simple educational AI predictor for a capstone demo."""

    def __init__(self):
        self.supported_pairs = {
            'EUR/USD': 1.0850,
            'GBP/USD': 1.2635,
            'USD/JPY': 156.20,
            'AUD/USD': 0.6600,
            'USD/CAD': 1.3700
        }

    def _fake_historical_prices(self, base_price):
        prices = []
        price = base_price
        for _ in range(30):
            price += random.uniform(-0.01, 0.01) * base_price
            prices.append(round(price, 6))
        return prices

    def predict(self, currency_pair):
        pair = currency_pair.upper().replace('-', '/')
        base_price = self.supported_pairs.get(pair, 1.0000)
        prices = self._fake_historical_prices(base_price)

        x = np.arange(len(prices)).reshape(-1, 1)
        y = np.array(prices)
        model = LinearRegression()
        model.fit(x, y)
        next_price = float(model.predict([[len(prices)]])[0])

        change = next_price - prices[-1]
        if change > 0:
            signal = 'buy'
        elif change < 0:
            signal = 'sell'
        else:
            signal = 'hold'

        confidence = min(95, max(55, abs(change / prices[-1]) * 10000 + random.uniform(60, 85)))

        return {
            'currency_pair': pair,
            'current_price': round(prices[-1], 6),
            'predicted_price': round(next_price, 6),
            'signal': signal,
            'confidence_score': round(confidence, 2)
        }
