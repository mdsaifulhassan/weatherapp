from django.shortcuts import render
import requests

from weatherapp.models import Topic

def home(request):
    weather_data = None
    city = ""
    
    if request.method == "POST":
        city = request.POST.get('city')
        api_key = "0ca05306619ab0504cb88ff405d99728"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
        
        response = requests.get(url).json()
        
        if response.get('cod') == 200:
            weather_data = {
                'city': response['name'],
                'temperature': response['main']['temp'],
                'description': response['weather'][0]['description'],
                'icon': response['weather'][0]['icon'],
                'humidity': response['main']['humidity'],
                'wind': response['wind']['speed'],
            }
        else:
            weather_data = {'error': 'City not found!'}

    return render(request, 'home.html', {'weather': weather_data})

def topics(request):
    topics=Topic.objects.all()
    context = {'topics':topics}
    return render(request,'topics.html',context)

def topic(request,topic_id):
    topic= Topic.objects.get(id=topic_id)
    entries = topic.entry_set.order_by('date')   
    context ={'entries':entries, 'topic':topic}
    return render(request,'entry.html',context)