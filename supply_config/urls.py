
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('analytics.urls')),
    path('suppliers/', include('suppliers.urls')),
    path('urban-mining/', include('urban_mining.urls')),
    path('procurement/', include('procurement.urls')),
    path('inventory/', include('inventory.urls')),
    path('logistics/', include('logistics.urls')),
    path('manufacturing/', include('manufacturing.urls')),
    path('customer-service/', include('customer_service.urls')),

    path('ml/', include('ml_engine.urls')),
]





