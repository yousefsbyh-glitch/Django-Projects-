from django.urls import path
from . import views

urlpatterns = [
    path('', views.DeliveryListView.as_view(), name='delivery_list'),
    path('add/', views.DeliveryCreateView.as_view(), name='delivery_create'),
    path('<int:pk>/', views.DeliveryDetailView.as_view(), name='delivery_detail'),
    path('<int:pk>/edit/', views.DeliveryUpdateView.as_view(), name='delivery_update'),
    path('<int:pk>/delete/', views.DeliveryDeleteView.as_view(), name='delivery_delete'),
    path('api/deliveries/', views.delivery_api, name='delivery_api'),
]

