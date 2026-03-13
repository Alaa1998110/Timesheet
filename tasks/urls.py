from django.urls import path
from . import views


urlpatterns = [
    path('list_tasks/', views.ListTasks.as_view(), name='list_tasks'),
    path('add', views.AddTasks.as_view(), name='add_tasks'),
    path('delete/<int:pk>/', views.DeleteTasks.as_view(), name='delete_tasks'),
    path('detail/<int:pk>/', views.DetailTasks.as_view(), name='detail_tasks'),
    path('update/<int:pk>/', views.UpdateTasks.as_view(), name='update_tasks'),
]
