from django.urls import path
from weatherapp import views

urlpatterns = [
    path('', views.home, name='home'),
    path('topics',views.topics,name='topics'),
    path('entries/<int',views.topics,name='topics')
]
