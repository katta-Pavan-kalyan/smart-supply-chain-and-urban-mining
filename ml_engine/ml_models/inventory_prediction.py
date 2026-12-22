
import pandas as pd

from sklearn.ensemble import RandomForestRegressor

from inventory.models import Inventory


def predict_inventory():

    # Fetch actual inventory records
    records = Inventory.objects.all().values(
        'item_name',
        'quantity',
        'updated_at'
    )

    df = pd.DataFrame(list(records))

    if df.empty:
        return {
            'prediction': None,
            'message': 'No inventory records available.'
        }

    # Convert update dates
    df['updated_at'] = pd.to_datetime(df['updated_at'])

    # Group stock by month
    df['month'] = (
        df['updated_at'].dt.year * 12
        + df['updated_at'].dt.month
    )

    monthly_data = (
        df.groupby('month')['quantity']
        .sum()
        .reset_index()
    )

    if len(monthly_data) < 3:
        return {
            'prediction': None,
            'message': (
                'Insufficient historical inventory data. '
                'At least 3 months of records are required.'
            )
        }

    X = monthly_data[['month']]
    y = monthly_data['quantity']

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    next_month = pd.DataFrame({
        'month': [monthly_data['month'].max() + 1]
    })

    prediction = model.predict(next_month)[0]

    return {
        'prediction': round(float(prediction), 2),
        'message': 'Prediction generated using inventory database records.'
    }

