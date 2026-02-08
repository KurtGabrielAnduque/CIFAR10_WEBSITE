from django.urls import path

from firstbackend import views

# define the url pattern

urlpatterns = [
    path('', views.predict, name = 'home'),
    path('homepage/', views.predict, name = 'homepage')
]