from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome_screen, name='welcome'),
    path('base/', views.base, name='base'),
    path('servicos-digitais/', views.servicos_digitais, name='servicos_digitais'),
    path('servicos/orgao/<int:orgao_id>/', views.servicos_list, name='servicos_list'),
    path('eventos/', views.events_by_orgao, name='eventos'),
    path('eventos/<int:orgao_id>/', views.events_list, name='eventos_por_orgao'),
]
