import re
from rest_framework import serializers
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'rut', 'nombre', 'correo', 'telefono']

    def validate_rut(self, value):
        rut_limpio = value.strip().replace('.', '').upper()
        if ' ' in rut_limpio or '-' not in rut_limpio:
            raise serializers.ValidationError(
                "El RUT no debe tener espacios y debe incluir guion verificador (ej. 12345678-9)."
            )
        if not re.match(r'^\d{7,8}-[\dK]$', rut_limpio):
            raise serializers.ValidationError("Formato de RUT inválido.")
        return rut_limpio


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = ['id', 'nombre', 'descripcion', 'activo']


class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source='propietario.nombre', read_only=True)

    class Meta:
        model = Vehiculo
        fields = ['id', 'patente', 'marca', 'modelo', 'anio', 'propietario', 'propietario_nombre']

    def validate_anio(self, value):
        if not (1960 <= value <= 2027):
            raise serializers.ValidationError("El año del vehículo debe estar entre 1960 y 2027.")
        return value

    def validate_patente(self, value):
        patente_norm = value.strip().replace('-', '').replace(' ', '').upper()
        if len(patente_norm) < 6 or not patente_norm.isalnum():
            raise serializers.ValidationError(
                "La patente debe contener al menos 6 caracteres alfanuméricos."
            )
        return patente_norm


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source='vehiculo.patente', read_only=True)
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = [
            'id', 'folio', 'vehiculo', 'vehiculo_patente',
            'categoria', 'categoria_nombre', 'diagnostico',
            'costo_total', 'estado', 'fecha_creacion'
        ]
        read_only_fields = ['fecha_creacion']

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError("El costo_total debe ser estrictamente mayor a 0.")
        return value

    def validate(self, data):
        categoria = data.get('categoria', getattr(self.instance, 'categoria', None))
        estado = data.get('estado', getattr(self.instance, 'estado', 'INGRESADA'))
        diagnostico = data.get('diagnostico', getattr(self.instance, 'diagnostico', ''))

        if categoria and not categoria.activo:
            raise serializers.ValidationError({
                "categoria": "No se permite crear ni actualizar una orden asociada a una categoría inactiva."
            })

        if estado == 'FINALIZADA' and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                "diagnostico": "Para finalizar la orden, el diagnóstico debe tener al menos 15 caracteres."
            })

        return data