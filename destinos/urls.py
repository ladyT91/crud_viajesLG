from django.urls import path
from destinos import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.destinos_list, name='destinos_list'),
    path('new/', views.create_destino, name='create_destino'),
    path('delete/<int:pk>/', views.delete_destino, name='delete_destino'),
    path('update/<int:pk>/', views.update_destino, name='update_destino'),
    path('pdf/', views.generar_pdf_destino, name='generar_pdf_destino'),

    #rutas para login

    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name= 'logout'),
    path('register/', views.register, name='register'),

]



