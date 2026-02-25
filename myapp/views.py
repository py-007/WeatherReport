from django.shortcuts import render
import json
import requests
# Create your views here.

def wheather_view(request):
    api_key = '07df89e9b0bf0ea92ef624a2c7598ae8'
    data =''
    if request.method == 'POST':
        city_name = request.POST['city']
        api = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units = metric"
        res = requests.get(api)
        data = res.json()
    return render(request,'info.html',{'data':data})