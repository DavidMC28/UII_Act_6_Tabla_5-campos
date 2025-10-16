from django.shortcuts import render

# Create your views here.
from .models import Venta # ¡Importaremos nuestro modelo Autor más adelante!

def index(request):
    # Aquí es donde obtendremos los datos de los autores (cuando creemos el modelo)
    # Por ahora, podemos enviar un mensaje simple o una lista vacía
    ventas = Venta.objects.all() # Esto dará un error hasta que creemos el modelo Autor
                                 # Lo comentamos por ahora, o lo cambiamos a una lista vacía
    
    # Para que no de error ahora mismo:
    # autores = [] # Lista vacía para empezar

    context = {
        'ventas': "Listado de ventas",
        'ventas': ventas,
    }
    return render(request, 'app_ventas/index.html', context)