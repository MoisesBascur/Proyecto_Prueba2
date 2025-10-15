# api_app/admin.py

from django.contrib import admin
# Importamos todos los modelos que creamos en models.py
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

# Registramos cada modelo para que sea visible en el panel de administración

admin.site.register(Especialidad)
admin.site.register(Paciente)
admin.site.register(Medico)
admin.site.register(ConsultaMedica)
admin.site.register(Tratamiento)
admin.site.register(Medicamento)
admin.site.register(RecetaMedica)
admin.site.register(HorarioDisponible)