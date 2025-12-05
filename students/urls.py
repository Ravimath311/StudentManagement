from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/', views.student_list, name='student_list'),
    path('students/create/', views.student_create, name='student_create'),
    path('students/update/<int:id>/', views.student_update, name='student_update'),
    path('students/<int:id>/', views.student_detail, name='student_detail'),
    path('students/delete/<int:id>/', views.student_delete, name='student_delete'),
]
