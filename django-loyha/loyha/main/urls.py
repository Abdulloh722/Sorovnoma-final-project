from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('control/', views.control, name='control'),
    path('details/<int:id>/', views.details, name='details'),
    path('results/<int:id>/', views.results, name='results'),
    path('result_admin/<int:id>/', views.results_admin, name='result_admin'),
    path('create/', views.create_question, name='create_question'),
    path('update/<int:id>/', views.update_question, name='update_question'),
    path('details_admin/<int:id>/', views.details_control, name='details_control'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('admin_create_quest/', views.create_question_admin, name="cr_admin"),
    path('manipulate/', views.login, name="login-admin"),
]