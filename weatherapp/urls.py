from os import path

from weatherapp import views


urlpatterns = [
    path('',views.home,name='Home')
]
