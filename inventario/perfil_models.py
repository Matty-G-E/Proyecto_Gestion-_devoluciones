from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    TIPO_CHOICES = [
        ('admin', 'Administrador (Acceso Total)'),
        ('operativo', 'Operativo del Flujo'),
        ('empleado', 'Empleado Regular'),
    ]
    
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    tipo_usuario = models.CharField(max_length=20, choices=TIPO_CHOICES, default='empleado')
    
    def __str__(self):
        return f"{self.usuario.username} - {self.get_tipo_usuario_display()}"
