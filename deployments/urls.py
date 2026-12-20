from django.urls import path
from .views import (
    deployment_list_view,
    create_deployment_view,
    deployment_detail_view,
)

urlpatterns = [
    path('', deployment_list_view, name='deployment_list'),
    path('create/', create_deployment_view, name='create_deployment'),
    path('<int:pk>/', deployment_detail_view, name='deployment_detail'),
]