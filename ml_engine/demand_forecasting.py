
import pandas as pd

from sklearn.ensemble import RandomForestRegressor

from procurement.models import Procurement


def predict_demand():

    # Fetch actual procurement records
    records = Procurement.objects.all().values(
        'order_date',
        'quantity'
    )

    df = pd.DataFrame(list(records))

    # Check whether data exists
    if df.empty:
        return {
            'prediction': None,
            'message': 'No procurement records available.'
        }

    # Convert order dates into monthly periods
    df['order_date'] = pd.to_datetime(df['order_date'])

    df['month'] = (
        df['order_date'].dt.year * 12
        + df['order_date'].dt.month
    )

    # Calculate monthly demand
    monthly_data = (
        df.groupby('month')['quantity']
        .sum()
        .reset_index()
    )

    # One month of data is insufficient for forecasting
    if len(monthly_data) < 3:
        return {
            'prediction': None,
            'message': (
                'Insufficient historical data. '
                'At least 3 months of procurement records '
                'are required.'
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
        'message': 'Prediction generated using procurement data.'
    }
