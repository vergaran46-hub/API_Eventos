from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import Categoria, Etiqueta, Evento


# ---------- Categorías y etiquetas ----------

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ['id', 'nombre']


# ---------- Eventos ----------

class EventoSerializer(serializers.ModelSerializer):
    titulo = serializers.CharField(min_length=3, max_length=200)
    descripcion = serializers.CharField(min_length=10)
    lugar = serializers.CharField(min_length=1, max_length=150)
    categoria_detalle = CategoriaSerializer(source='categoria', read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source='etiquetas', many=True, read_only=True)
    organizador = serializers.CharField(source='organizador.username', read_only=True)

    class Meta:
        model = Evento
        fields = ['id', 'titulo', 'descripcion', 'lugar', 'categoria', 'categoria_detalle',
                  'etiquetas', 'etiquetas_detalle', 'organizador']


# ---------- Usuarios ----------

class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password2']

    def validate(self, datos):
        if datos['password'] != datos['password2']:
            raise serializers.ValidationError({'password2': 'Las contraseñas no coinciden.'})
        return datos

    def create(self, datos):
        datos.pop('password2')
        return User.objects.create_user(**datos)


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
