from django.shortcuts import render
from .models import Customer


# Create your views here.
def index(request):
    cr_data = Customer.objects.all()
    data = {"cr_data": cr_data}
    return render(request, "CRM/index.html", data)

def customer_detail(request, id):
    customer = Customer.objects.get(id=id)
    org = {"customer": customer}
    return render(request, 'customer_detail.html', org)