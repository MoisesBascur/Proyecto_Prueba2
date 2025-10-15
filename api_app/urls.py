from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Creamos un router que manejará las URLs de la API
router = DefaultRouter()

# Registramos cada ViewSet con una ruta específica
router.register(r'especialidades', views.EspecialidadViewSet)
router.register(r'pacientes', views.PacienteViewSet)
router.register(r'medicos', views.MedicoViewSet)
router.register(r'consultas-medicas', views.ConsultaMedicaViewSet)
router.register(r'tratamientos', views.TratamientoViewSet)
router.register(r'medicamentos', views.MedicamentoViewSet)
router.register(r'recetas-medicas', views.RecetaMedicaViewSet)
router.register(r'horarios-disponibles', views.HorarioDisponibleViewSet)

# Las URLs de la API son generadas automáticamente por el router.
# --- URLs de las Páginas Web ---
urlpatterns = [
    # Páginas principales
    path('', views.home, name='home'),
    path('quienes-somos/', views.quienes_somos, name='quienes_somos'),
    path('servicios/', views.servicios, name='servicios'),
    path('contacto/', views.contacto, name='contacto'),
    
    # Ruta para incluir las URLs de la API, que estarán bajo el prefijo /api/
    path('api/', include(router.urls)),
]