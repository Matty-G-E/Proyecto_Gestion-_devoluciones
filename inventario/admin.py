from django.contrib import admin
from .models import Ticket, ProductoTicket, HistorialTicket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['id', 'proveedor', 'factura', 'prioridad', 'estado', 'corresponde_devolver', 'es_santiago', 'creado_por', 'fecha_creacion']
    list_filter = ['estado', 'prioridad', 'fecha', 'proveedor', 'corresponde_devolver', 'es_santiago']
    search_fields = ['proveedor', 'factura']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion']
    fieldsets = (
        ('Información Básica', {
            'fields': ('proveedor', 'factura', 'fecha', 'factura_bodega', 'prioridad')
        }),
        ('Estado del Flujo', {
            'fields': ('estado', 'corresponde_devolver', 'es_santiago', 'proveedor_recibe_local', 'motivo_rechazo')
        }),
        ('Responsables', {
            'fields': ('creado_por', 'jesus_jara', 'jefe_bodega', 'leo_figueroa', 'fernanda_seyler')
        }),
        ('Fechas', {
            'fields': ('fecha_creacion', 'fecha_actualizacion', 'fecha_cierre')
        }),
    )

@admin.register(ProductoTicket)
class ProductoTicketAdmin(admin.ModelAdmin):
    list_display = ['ticket', 'codigo_producto', 'descripcion', 'cantidad']
    list_filter = ['ticket']
    search_fields = ['codigo_producto', 'descripcion']

@admin.register(HistorialTicket)
class HistorialTicketAdmin(admin.ModelAdmin):
    list_display = ['ticket', 'usuario', 'accion', 'fecha']
    list_filter = ['accion', 'fecha']