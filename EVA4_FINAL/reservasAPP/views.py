from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Reserva
from .serializers import ReservaSerializer
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ReservaForm

@api_view(['GET', 'POST'])
def reserva_list_api(request):
    if request.method == 'GET':
        # Listar ordenadas por fecha [cite: 21]
        reservas = Reserva.objects.all().order_order_by('fecha')
        serializer = ReservaSerializer(reservas, many=True)
        return Response(serializer.data) # Genera salida JSON [cite: 4]

    if request.method == 'POST':
        serializer = ReservaSerializer(data=request.data)
        if serializer.is_valid(): # Validar datos en API [cite: 43]
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def reserva_detail_api(request, pk):
    try:
        reserva = Reserva.objects.get(pk=pk) # Buscar por ID [cite: 21]
    except Reserva.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ReservaSerializer(reserva)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = ReservaSerializer(reserva, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        reserva.delete() # Eliminar [cite: 21]
        return Response(status=status.HTTP_204_NO_CONTENT)


# Página principal (Index/Landing) [cite: 10]
def index(request):
    return render(request, 'reservasAPP/index.html')

# Listado de reservas [cite: 13]
def listar_reservas(request):
    reservas = Reserva.objects.all()
    return render(request, 'reservasAPP/reservas.html', {'reservas': reservas})

# Agregar reserva [cite: 13]
def agregar_reserva(request):
    form = ReservaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('listar_reservas')
    return render(request, 'reservasAPP/form_reserva.html', {'form': form})