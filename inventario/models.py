from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    TIPO_CHOICES = [
        ('admin', 'Administrador'),
        ('operativo', 'Operativo'),
        ('usuario', 'Usuario'),
    ]
    
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    tipo_usuario = models.CharField(max_length=20, choices=TIPO_CHOICES, default='usuario')
    cargo = models.CharField(max_length=100, blank=True, null=True, help_text='Ej: Jefe de Bodega, Coordinador, Supervisor')
    
    def __str__(self):
        return f"{self.usuario.username} - {self.get_tipo_usuario_display()}"

class Ticket(models.Model):
    PRIORIDAD_CHOICES = [
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
        ('critica', 'Crítica'),
    ]
    
    ESTADO_CHOICES = [
        ('recibido_jesus', 'Recibido por Jesús Jara'),
        ('asignado_jefe_bodega', 'Asignado a Jefe de Bodega'),
        ('asignado_leo', 'Asignado a Leo Figueroa'),
        ('evaluando_recepcion_local', 'Evaluando Recepción Local'),
        ('gestionando_devolucion', 'Gestionando Devolución'),
        ('enviando_santiago', 'Enviando a Santiago'),
        ('cerrado', 'Cerrado'),
    ]
    
    # Campos específicos del ticket
    proveedor = models.CharField(max_length=200)
    factura = models.CharField(max_length=100)
    fecha = models.DateField()
    factura_bodega = models.CharField(max_length=100)
    
    # Campos específicos del flujo de devolución
    corresponde_devolver = models.BooleanField(null=True, blank=True)
    es_santiago = models.BooleanField(null=True, blank=True)
    proveedor_recibe_local = models.BooleanField(null=True, blank=True)
    motivo_rechazo = models.TextField(blank=True)
    sucursal = models.CharField(max_length=50, blank=True, null=True)
    notificacion_vista = models.BooleanField(default=False)
    
    # Responsables específicos
    jesus_jara = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_jesus')
    jefe_bodega = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_jefe_bodega')
    leo_figueroa = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_leo')
    fernanda_seyler = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_fernanda')
    
    prioridad = models.CharField(max_length=10, choices=PRIORIDAD_CHOICES, default='media')
    estado = models.CharField(max_length=30, choices=ESTADO_CHOICES, default='recibido_jesus')
    
    # Usuario que crea el ticket
    creado_por = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tickets_creados')
    
    # Asignaciones por nivel
    asignado_nivel1 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_nivel1')
    asignado_nivel2 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_nivel2')
    asignado_nivel3 = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_nivel3')
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    fecha_cierre = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"#{self.id} - {self.proveedor} - {self.factura}"

class ProductoTicket(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='productos')
    codigo_producto = models.CharField(max_length=100)
    descripcion = models.TextField()
    cantidad = models.IntegerField()
    
    def __str__(self):
        return f"{self.codigo_producto} - {self.cantidad}"

class HistorialTicket(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='historial')
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    accion = models.CharField(max_length=100)
    comentario = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.ticket} - {self.accion}"