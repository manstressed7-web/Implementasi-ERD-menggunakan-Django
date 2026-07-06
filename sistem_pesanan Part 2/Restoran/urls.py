from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('pesanan/<str:nama>/', views.pesanan, name='pesanan'),

    path('restoran/<str:nama>/', views.restoran, name='restoran'),

    path('menu/<str:nama_menu>/', views.menu, name='menu'),
]