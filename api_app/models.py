from django.db import models

class Especialidad(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

class Paciente(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    tipo_sangre = models.CharField(max_length=5, blank=True, null=True)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    direccion = models.CharField(max_length=200, blank=True, null=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.rut})"

class Medico(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    activo = models.BooleanField(default=True)
    especialidad = models.ForeignKey(Especialidad, on_delete=models.SET_NULL, null=True, related_name='medicos')

    def __str__(self):
        return f"Dr. {self.nombre} {self.apellido} ({self.especialidad})"

class ConsultaMedica(models.Model):
    # MEJORA 1: Implementación de CHOICES para el campo 'estado'
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('REALIZADA', 'Realizada'),
        ('CANCELADA', 'Cancelada'),
        ('REAGENDADA', 'Reagendada'),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='consultas')
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE, related_name='consultas_dadas')
    fecha_consulta = models.DateTimeField(auto_now_add=True)
    motivo = models.TextField()
    diagnostico = models.TextField(blank=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default='PENDIENTE' # Se establece 'Pendiente' como valor por defecto
    )

    def __str__(self):
        return f"Consulta de {self.paciente} con {self.medico} el {self.fecha_consulta.strftime('%Y-%m-%d %H:%M')}"

class Tratamiento(models.Model):
    consulta = models.ForeignKey(ConsultaMedica, on_delete=models.CASCADE, related_name='tratamientos')
    descripcion = models.TextField()
    duracion_dias = models.IntegerField()
    observaciones = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Tratamiento para consulta {self.consulta.id}: {self.descripcion[:50]}..."

class Medicamento(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    laboratorio = models.CharField(max_length=100, blank=True, null=True)
    stock = models.IntegerField(default=0)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre

class RecetaMedica(models.Model):
    tratamiento = models.ForeignKey(Tratamiento, on_delete=models.CASCADE, related_name='recetas')
    medicamento = models.ForeignKey(Medicamento, on_delete=models.CASCADE, related_name='recetas_asociadas')
    dosis = models.CharField(max_length=100)
    frecuencia = models.CharField(max_length=100)
    duracion = models.CharField(max_length=100)

    def __str__(self):
        return f"Receta para {self.tratamiento.consulta.paciente} - {self.medicamento.nombre}"

# MEJORA 2: CREACIÓN DE UNA NUEVA TABLA (NUEVO MODELO)
class HorarioDisponible(models.Model):
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE, related_name='horarios_disponibles')
    fecha_hora_inicio = models.DateTimeField()
    fecha_hora_fin = models.DateTimeField()
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return f"Horario de {self.medico} - {self.fecha_hora_inicio.strftime('%Y-%m-%d %H:%M')} a {self.fecha_hora_fin.strftime('%H:%M')}"

    class Meta:
        # Esto mejora cómo se muestra el nombre en el admin de Django
        verbose_name_plural = "Horarios Disponibles"