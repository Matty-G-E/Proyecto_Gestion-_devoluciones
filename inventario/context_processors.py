from .models import Ticket

def notificaciones_count(request):
    """Context processor para contar notificaciones pendientes"""
    count = 0
    if request.user.is_authenticated:
        count = Ticket.objects.filter(
            fernanda_seyler=request.user,
            notificacion_vista=False
        ).count()
    return {'notificaciones_count': count}
