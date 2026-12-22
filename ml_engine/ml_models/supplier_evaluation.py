
import pandas as pd

from sklearn.ensemble import RandomForestClassifier


def evaluate_supplier(rating, delivery_performance, quality, cost):

    # Sample supplier training data
    data = {
        'rating': [5, 4, 3, 2, 1, 5, 4, 2, 3, 1],
        'delivery': [95, 85, 70, 50, 30, 98, 80, 45, 65, 20],
        'quality': [95, 85, 70, 50, 30, 98, 80, 40, 65, 20],
        'cost': [10, 20, 30, 40, 50, 12, 22, 45, 32, 55],
        'category': [
            'Good', 'Good', 'Average', 'Poor', 'Poor',
            'Good', 'Good', 'Poor', 'Average', 'Poor'
        ]
    }

    df = pd.DataFrame(data)

    X = df[['rating', 'delivery', 'quality', 'cost']]
    y = df['category']

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    # Evaluate the given supplier
    supplier = pd.DataFrame([{
        'rating': rating,
        'delivery': delivery_performance,
        'quality': quality,
        'cost': cost
    }])

    prediction = model.predict(supplier)

    return prediction[0]
