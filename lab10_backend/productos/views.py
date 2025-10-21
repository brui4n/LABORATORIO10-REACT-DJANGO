from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Producto
import json


def listar_productos(request):
    productos = list(Producto.objects.values('codigo', 'descripcion', 'precio'))
    return JsonResponse(productos, safe=False)


@csrf_exempt
@require_http_methods(["POST"])
def agregar_producto(request):
    try:
        data = json.loads(request.body)
        descripcion = data.get('descripcion')
        precio = data.get('precio')

        if not descripcion or not precio:
            return JsonResponse({'error': 'Datos incompletos'}, status=400)

        nuevo = Producto.objects.create(descripcion=descripcion, precio=precio)
        return JsonResponse({
            'codigo': nuevo.codigo,
            'descripcion': nuevo.descripcion,
            'precio': float(nuevo.precio)
        }, status=201)

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)