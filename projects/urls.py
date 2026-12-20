from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    ProjectViewSet,
    create_project_view,
    project_list_view,
    project_detail_view,
    project_edit_view,
    project_delete_view,
)

router = DefaultRouter()
router.register('projects', ProjectViewSet, basename='project-api')

urlpatterns = [
    path('', project_list_view, name='project_list'),
    path('create/', create_project_view, name='create_project'),
    path('<int:pk>/', project_detail_view, name='project_detail'),
    path('<int:pk>/edit/', project_edit_view, name='project_edit'),
    path('<int:pk>/delete/', project_delete_view, name='project_delete'),
]

urlpatterns += router.urls