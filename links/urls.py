from django.urls import path
from links.views import *

urlpatterns = [
    path('', index, name='index')
]