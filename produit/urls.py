from django.contrib import admin
from django.urls import path, include
from .views import index, detail, moi

urlpatterns = [
    path('index/', index, name= 'index'),
    path('detail/', detail, name = 'detail'),
    path('moi/', moi, name = 'detail')
]


