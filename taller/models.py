from django.db import models

class Cliente(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(max_length=100, unique=True)
    telefono = models.CharField(max_length=15)

    def __str__(self):
        return self.nombre

class CategoriaServicio(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    activo = models.BooleanField(default=True)  

    def __str__(self):
        return self.nombre

class Vehiculo(models.Model):
    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    anio = models.PositiveIntegerField()
    propietario = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='vehiculos')

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.patente})"

class OrdenTrabajo(models.Model):
    ESTADO_CHOICES = [
        ('INGRESADA', 'Ingresada'),
        ('EN_REPARACION', 'En Reparación'),
        ('FINALIZADA', 'Finalizada'),
    ]

    folio = models.CharField(max_length=20, unique=True)
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.PROTECT, related_name='ordenes')
    categoria = models.ForeignKey(CategoriaServicio, on_delete=models.PROTECT, related_name='ordenes')
    diagnostico = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='ingresada')
    costo_total = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Orden {self.folio} - {self.vehiculo.patente} - {self.estado}"