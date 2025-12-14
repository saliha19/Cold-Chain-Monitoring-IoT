from django.urls import path
from . import views

urlpatterns = [
    path('value/', views.value, name='value'),
    path('table/', views.table, name='table'),
    path('chart-temp/', views.myChartTemp, name='myChartTemp'),
    path('chart-hum/', views.myChartHum, name='myChartHum'),
    path('json/', views.json_view, name='json'),
    path('logout/', views.logout_view, name='logout'),
]
