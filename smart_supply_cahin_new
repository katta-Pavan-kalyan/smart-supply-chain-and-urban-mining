
from django.shortcuts import render

from .demand_forecasting import predict_demand
from .ml_models.inventory_prediction import predict_inventory
from .ml_models.supplier_evaluation import evaluate_supplier


def ml_dashboard(request):

    demand_result = None
    inventory_result = None
    supplier_result = None
    error = None

    if request.method == 'POST':

        prediction_type = request.POST.get('prediction_type')

        try:

            if prediction_type == 'demand':
                demand_result = predict_demand()

            elif prediction_type == 'inventory':
                inventory_result = predict_inventory()

            elif prediction_type == 'supplier':

                rating = float(request.POST.get('rating'))
                delivery = float(request.POST.get('delivery'))
                quality = float(request.POST.get('quality'))
                cost = float(request.POST.get('cost'))

                supplier_result = evaluate_supplier(
                    rating,
                    delivery,
                    quality,
                    cost
                )

        except (TypeError, ValueError):
            error = 'Please enter valid numerical values.'

    context = {
        'demand_result': demand_result,
        'inventory_result': inventory_result,
        'supplier_result': supplier_result,
        'error': error,
    }

    return render(request, 'ml_engine/ml_dashboard.html', context)

