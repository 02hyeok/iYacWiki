from django.urls import path

from . import views

urlpatterns = [
    path("<int:pk>/", views.MedicineDetailView.as_view(), name="medicine_detail"),
    path('search/', views.DrugProductListView.as_view(), name='search'),
    path('random_medicine/', views.random_medicine_redirect, name='random_medicine_redirect'),
]
