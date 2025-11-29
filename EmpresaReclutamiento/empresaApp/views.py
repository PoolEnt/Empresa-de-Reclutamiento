from django.shortcuts import render
from empresaApp import models as datos

# Create your views here.

def index(request):
    return render(request,'index.html')

def personal(request):
    data={
        'personal':datos.personal
    }
    return render (request, 'personal.html',data)

def clientes(request):
    data={
        'clientes':datos.clientes
    }
    return render (request,'clientes.html', data)

def egresados(request):
    data={
        'egresados':datos.egresados
    }
    return render(request,'egresados.html',data)

#def info_empresa(request):
 #   data={
  #      'info_empresa':datos.info_empresa
   # }
    #return render(request,'index.html',data)

