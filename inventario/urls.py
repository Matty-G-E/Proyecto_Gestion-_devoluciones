from django.urls import path
from . import views
from .user_views import gestionar_usuarios, editar_usuario
from .auth_views import user_login, user_logout

urlpatterns = [
    # Autenticación
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    
    path('', views.dashboard, name='dashboard'),
    path('crear-ticket/', views.crear_ticket, name='crear_ticket'),
    path('tickets/', views.lista_tickets, name='lista_tickets'),
    path('tickets/cerrados/', views.tickets_cerrados, name='tickets_cerrados'),
    path('tickets/<int:ticket_id>/', views.detalle_ticket, name='detalle_ticket'),
    path('tickets/<int:ticket_id>/asignar/', views.asignar_ticket, name='asignar_ticket'),
    path('mis-tickets/', views.tickets_asignados, name='tickets_asignados'),
    path('tickets/<int:ticket_id>/procesar/', views.procesar_ticket, name='procesar_ticket'),
    
    # URLs del flujo de devolución
    path('tickets/<int:ticket_id>/recepcion-jesus/', views.recepcion_jesus, name='recepcion_jesus'),
    path('tickets/<int:ticket_id>/asignacion-responsable/', views.asignacion_responsable, name='asignacion_responsable'),
    path('tickets/<int:ticket_id>/gestion-jefe-bodega/', views.gestion_jefe_bodega, name='gestion_jefe_bodega'),
    path('tickets/<int:ticket_id>/gestion-leo/', views.gestion_leo, name='gestion_leo'),
    path('tickets/<int:ticket_id>/cerrar-bodega/', views.cerrar_ticket_bodega, name='cerrar_ticket_bodega'),
    
    # Notificaciones
    path('notificaciones/', views.notificaciones_fernanda, name='notificaciones_fernanda'),
    path('notificaciones/<int:ticket_id>/marcar-vista/', views.marcar_notificacion_vista, name='marcar_notificacion_vista'),
    
    # Gestión de usuarios
    path('usuarios/', gestionar_usuarios, name='gestionar_usuarios'),
    path('usuarios/<int:user_id>/editar/', editar_usuario, name='editar_usuario'),
]