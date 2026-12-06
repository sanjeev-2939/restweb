from django.contrib import admin
from django.urls import path
from restweb import views

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('administration/', views.administration, name='administration'),
    path('contact/', views.contact, name='contact'),
    path('admin/', admin.site.urls),
]
