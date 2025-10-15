from django.shortcuts import render
from rest_framework import viewsets
from .models import (
    Especialidad,
    Paciente,
    Medico,
    ConsultaMedica,
    Tratamiento,
    Medicamento,
    RecetaMedica,
    HorarioDisponible
)
from .serializers import (
    EspecialidadSerializer,
    PacienteSerializer,
    MedicoSerializer,
    ConsultaMedicaSerializer,
    TratamientoSerializer,
    MedicamentoSerializer,
    RecetaMedicaSerializer,
    HorarioDisponibleSerializer
)

# Vistas para las paginas HTML
def home(request):
    """
    Vista para renderizar la página de inicio (home.html).
    """
    return render(request, 'api_app/home.html')

def quienes_somos(request):
    """
    Vista para renderizar la página de Quiénes Somos.
    """
    return render(request, 'api_app/quienes_somos.html')

def servicios(request):
    """
    Vista para renderizar la página de Servicios.
    """
    return render(request, 'api_app/servicios.html')

def contacto(request):
    """
    Vista para renderizar la página de Contacto.
    """
    return render(request, 'api_app/contacto.html')

# ViewSets de la API
class EspecialidadViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows especialidades to be viewed or edited.
    """
    queryset = Especialidad.objects.all()
    serializer_class = EspecialidadSerializer

class PacienteViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows pacientes to be viewed or edited.
    """
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer

class MedicoViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows medicos to be viewed or edited.
    """
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer

class ConsultaMedicaViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows consultas medicas to be viewed or edited.
    """
    queryset = ConsultaMedica.objects.all()
    serializer_class = ConsultaMedicaSerializer

class TratamientoViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows tratamientos to be viewed or edited.
    """
    queryset = Tratamiento.objects.all()
    serializer_class = TratamientoSerializer

class MedicamentoViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows medicamentos to be viewed or edited.
    """
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer

class RecetaMedicaViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows recetas medicas to be viewed or edited.
    """
    queryset = RecetaMedica.objects.all()
    serializer_class = RecetaMedicaSerializer

class HorarioDisponibleViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows horarios disponibles to be viewed or edited.
    """
    queryset = HorarioDisponible.objects.all()
    serializer_class = HorarioDisponibleSerializer