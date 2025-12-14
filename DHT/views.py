from django.shortcuts import render, redirect
from django.contrib.auth import logout
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Dht11


def home(request):
    mesures = Dht11.objects.order_by('-dt')[:6]
    return render(request, 'home.html', {'mesures': mesures})

@api_view(['GET'])
def json_view(request):
    mesures = Dht11.objects.order_by('-dt')

    data = []
    for m in mesures:
        data.append({
            "temp": m.temp,
            "hum": m.hum,
            "dt": m.dt.strftime("%Y-%m-%d %H:%M:%S") if m.dt else None,
        })

    return Response({"measurements": data})

def value(request):
    """
    Page qui affiche la dernière mesure (temp + hum)
    """
    last = Dht11.objects.order_by('-dt').first()
    return render(request, 'value.html', {'last': last})


def table(request):
    """
    Page HTML : le tableau des mesures.
    Les données sont récupérées en AJAX via json_view.
    """
    return render(request, 'table.html')


def myChartTemp(request):
    """
    Page du graphique de température.
    (tu pourras plus tard lui passer des données si besoin)
    """
    return render(request, 'ChartTemp.html')


def myChartHum(request):
    """
    Page du graphique d'humidité.
    """
    return render(request, 'ChartHum.html')

def logout_view(request):
    logout(request)
    return redirect('home')
