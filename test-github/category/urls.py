from django.urls import path
from .views import CategoryDetailView, CategoryView 

urlpatterns = [
    path('categories/', CategoryView.as_view(), name='category'),
    path('categories/<int:pk>/', CategoryDetailView.as_view(), name='category-detail')
    
]