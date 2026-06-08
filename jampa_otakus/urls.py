from django.urls import path
from . import views

app_name = 'loja'

urlpatterns = [
    path('', views.home, name='home'),
    path('categoria/<slug:slug>/', views.categoria_produtos, name='categoria_produtos'),
    path('produto/<int:pk>/', views.detalhe_produto, name='detalhe_produto'),
]