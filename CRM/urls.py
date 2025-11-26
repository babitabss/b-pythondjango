# from django.contrib import admin
from django.urls import path
from . import views

app_name = 'CRM'

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('CRM/', views.index, name='index'),
    path('CRM/<int:id>/', views.customer_detail, name='customer_detail'),
]