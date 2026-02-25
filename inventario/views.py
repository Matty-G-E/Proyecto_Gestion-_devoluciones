from django.shortcuts import render, redirect, get_object_or_404
from .models import Ticket, ProductoTicket, HistorialTicket
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import models
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .permissions import es_admin, es_operativo, es_usuario, puede_ver_todos_tickets, puede_gestionar_usuarios

@login_required
def dashboard(request):
    user = request.user
    context = {}
    
    # Obtener tickets según permisos
    if puede_ver_todos_tickets(user):
        tickets = Ticket.objects.exclude(estado='cerrado').order_by('-fecha_creacion')
        context['total_tickets'] = Ticket.objects.count()
        context['tickets_abiertos'] = Ticket.objects.exclude(estado='cerrado').count()
        context['tickets_cerrados'] = Ticket.objects.filter(estado='cerrado').count()
        context['es_admin'] = True
    elif es_operativo(user):
        tickets = Ticket.objects.filter(
            models.Q(jesus_jara=user) | 
            models.Q(leo_figueroa=user) | 
            models.Q(jefe_bodega=user) |
            models.Q(creado_por=user)
        ).exclude(estado='cerrado').distinct().order_by('-fecha_creacion')
        context['tickets_asignados'] = tickets.count()
        context['es_operativo'] = True
    else:
        tickets = Ticket.objects.filter(creado_por=user).exclude(estado='cerrado').order_by('-fecha_creacion')
        context['mis_tickets'] = tickets.count()
        context['tickets_pendientes'] = tickets.count()
        context['es_usuario'] = True
    
    # Calcular días sin gestión para cada ticket
    from datetime import datetime, date
    tickets_con_dias = []
    for ticket in tickets:
        # Obtener última gestión del historial
        ultimo_historial = ticket.historial.order_by('-fecha').first()
        if ultimo_historial:
            ultima_gestion = ultimo_historial.fecha.date() if hasattr(ultimo_historial.fecha, 'date') else ultimo_historial.fecha
        else:
            ultima_gestion = ticket.fecha_creacion.date() if hasattr(ticket.fecha_creacion, 'date') else ticket.fecha_creacion
        
        # Calcular días sin gestión
        hoy = date.today()
        dias_sin_gestion = (hoy - ultima_gestion).days
        
        # Determinar responsable actual
        if ticket.jefe_bodega:
            responsable = ticket.jefe_bodega.get_full_name() or ticket.jefe_bodega.username
        elif ticket.leo_figueroa:
            responsable = ticket.leo_figueroa.get_full_name() or ticket.leo_figueroa.username
        elif ticket.jesus_jara:
            responsable = ticket.jesus_jara.get_full_name() or ticket.jesus_jara.username
        else:
            responsable = "Sin asignar"
        
        tickets_con_dias.append({
            'ticket': ticket,
            'ultima_gestion': ultima_gestion,
            'dias_sin_gestion': dias_sin_gestion,
            'responsable': responsable
        })
    
    context['tickets_con_dias'] = tickets_con_dias
    
    return render(request, 'inventario/dashboard.html', context)

@login_required
def crear_ticket(request):
    if request.method == 'POST':
        # Buscar usuario Jesús Jara existente
        try:
            jesus = User.objects.get(username='jesus_jara')
        except User.DoesNotExist:
            messages.error(request, 'Usuario jesus_jara no existe. Crea el usuario primero.')
            return redirect('gestionar_usuarios')
        
        # Crear el ticket principal
        ticket = Ticket.objects.create(
            proveedor=request.POST['proveedor'],
            factura=request.POST['factura'],
            fecha=request.POST['fecha'],
            factura_bodega=request.POST['factura_bodega'],
            prioridad=request.POST['prioridad'],
            creado_por=request.user,
            estado='recibido_jesus',
            jesus_jara=jesus
        )
        
        # Registrar en historial
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=request.user,
            accion='Solicitud creada y asignada a Jesús Jara',
            comentario='Ticket creado por empleado y enviado automáticamente a Jesús Jara para evaluación'
        )
        
        # Crear los productos asociados
        codigos = request.POST.getlist('codigo_producto[]')
        descripciones = request.POST.getlist('descripcion[]')
        cantidades = request.POST.getlist('cantidad[]')
        
        for i in range(len(codigos)):
            ProductoTicket.objects.create(
                ticket=ticket,
                codigo_producto=codigos[i],
                descripcion=descripciones[i],
                cantidad=int(cantidades[i])
            )
        
        return redirect('lista_tickets')
    return render(request, 'inventario/crear_ticket.html')

@login_required
def lista_tickets(request):
    user = request.user
    
    # Debug: verificar permisos
    tiene_perfil = hasattr(user, 'perfil')
    tipo_usuario = user.perfil.tipo_usuario if tiene_perfil else 'sin_perfil'
    es_admin_result = es_admin(user)
    es_operativo_result = es_operativo(user)
    puede_ver_todos = puede_ver_todos_tickets(user)
    
    # Administradores ven todos los tickets
    if puede_ver_todos_tickets(user):
        tickets = Ticket.objects.all().order_by('-fecha_creacion')
        titulo = "Todos los Tickets (Admin)"
    # Operativos ven SOLO tickets asignados a ellos
    elif es_operativo(user):
        tickets = Ticket.objects.filter(
            models.Q(jesus_jara=user) | 
            models.Q(leo_figueroa=user) | 
            models.Q(jefe_bodega=user)
        ).exclude(estado='cerrado').distinct().order_by('-fecha_creacion')
        titulo = "Mis Tickets Asignados"
    # Usuarios solo ven tickets que crearon
    else:
        tickets = Ticket.objects.filter(creado_por=user).order_by('-fecha_creacion')
        titulo = "Mis Tickets"
    
    context = {
        'tickets': tickets,
        'titulo': titulo,
        'debug_perfil': tiene_perfil,
        'debug_tipo': tipo_usuario,
        'debug_es_admin': es_admin_result,
        'debug_es_operativo': es_operativo_result,
        'debug_puede_ver_todos': puede_ver_todos,
    }
    return render(request, 'inventario/lista_tickets.html', context)

@login_required
def detalle_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    user = request.user
    
    # Verificar permisos de acceso
    if not puede_ver_todos_tickets(user):
        # Operativos solo ven tickets asignados a ellos
        if es_operativo(user):
            if ticket.jesus_jara != user and ticket.leo_figueroa != user and ticket.jefe_bodega != user:
                messages.error(request, 'No tienes permiso para ver este ticket')
                return redirect('lista_tickets')
        # Usuarios solo ven tickets que crearon
        elif ticket.creado_por != user:
            messages.error(request, 'No tienes permiso para ver este ticket')
            return redirect('lista_tickets')
    
    return render(request, 'inventario/detalle_ticket.html', {'ticket': ticket})

@login_required
def asignar_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    usuarios = User.objects.all()
    
    if request.method == 'POST':
        nivel = request.POST['nivel']
        usuario_id = request.POST['usuario']
        comentario = request.POST.get('comentario', '')
        
        usuario = get_object_or_404(User, id=usuario_id)
        
        # Asignar según el nivel
        if nivel == '1':
            ticket.asignado_nivel1 = usuario
            ticket.estado = 'asignado_nivel1'
        elif nivel == '2':
            ticket.asignado_nivel2 = usuario
            ticket.estado = 'asignado_nivel2'
        elif nivel == '3':
            ticket.asignado_nivel3 = usuario
            ticket.estado = 'asignado_nivel3'
        
        ticket.save()
        
        # Crear historial
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=request.user if request.user.is_authenticated else usuario,
            accion=f'Asignado a Nivel {nivel}',
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
@login_required
def tickets_asignados(request):
    # Obtener tickets asignados al usuario actual
    user = request.user
    
    tickets = Ticket.objects.filter(
        models.Q(jesus_jara=user) | 
        models.Q(leo_figueroa=user) | 
        models.Q(jefe_bodega=user)
    ).exclude(estado='cerrado').order_by('-fecha_actualizacion')
    
    return render(request, 'inventario/tickets_asignados.html', {'tickets': tickets})

@login_required
def procesar_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    usuarios = User.objects.all()
    
    if request.method == 'POST':
        accion = request.POST['accion']
        comentario = request.POST.get('comentario', '')
        
        if accion == 'reasignar':
            usuario_id = request.POST.get('usuario')
            if usuario_id:
                usuario = get_object_or_404(User, id=usuario_id)
                
                # Asignar según el nivel actual
                if ticket.estado == 'asignado_nivel1':
                    ticket.asignado_nivel2 = usuario
                    ticket.estado = 'asignado_nivel2'
                elif ticket.estado == 'asignado_nivel2':
                    ticket.asignado_nivel3 = usuario
                    ticket.estado = 'asignado_nivel3'
                    
        elif accion == 'cerrar':
            ticket.estado = 'cerrado'
            ticket.fecha_cierre = timezone.now()
        
        ticket.save()
        
        # Crear historial
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=request.user if request.user.is_authenticated else User.objects.get(username='admin'),
            accion=accion.title(),
            comentario=comentario
        )
        
        return redirect('tickets_asignados')
    
    return render(request, 'inventario/procesar_ticket.html', {
        'ticket': ticket,
        'usuarios': usuarios
    })

# ===== VISTAS DEL FLUJO DE DEVOLUCIÓN =====

@login_required
def recepcion_jesus(request, ticket_id):
    """Jesús Jara evalúa la solicitud con flujo automatizado"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # Obtener lista de jefes de bodega
    from .models import PerfilUsuario
    jefes_bodega = User.objects.filter(perfil__tipo_usuario='jefe_bodega')
    
    if request.method == 'POST':
        corresponde = request.POST.get('corresponde_devolver') == 'si'
        comentario = request.POST.get('comentario', '')
        user = request.user if request.user.is_authenticated else User.objects.get(username='admin')
        
        ticket.corresponde_devolver = corresponde
        
        if not corresponde:
            ticket.estado = 'cerrado'
            ticket.motivo_rechazo = comentario
            ticket.fecha_cierre = timezone.now()
            
            try:
                fernanda = User.objects.get(username='fernanda_seyler')
                ticket.fernanda_seyler = fernanda
            except User.DoesNotExist:
                pass
            
            accion = 'Devolución RECHAZADA - Ticket cerrado y Fernanda Seyler notificada'
        else:
            es_santiago = request.POST.get('es_santiago') == 'si'
            ticket.es_santiago = es_santiago
            
            if es_santiago:
                try:
                    leo = User.objects.get(username='leo_figueroa')
                    ticket.leo_figueroa = leo
                    ticket.estado = 'asignado_leo'
                    accion = 'Devolución APROBADA - Asignado a Leo Figueroa (Santiago)'
                except User.DoesNotExist:
                    messages.error(request, 'ERROR: Usuario leo_figueroa no existe. Crea el usuario primero.')
                    return redirect('recepcion_jesus', ticket_id=ticket_id)
            else:
                sucursal = request.POST.get('jefe_bodega')
                if sucursal:
                    # Mapeo de sucursales a usernames
                    sucursal_map = {
                        'ANTOFAGASTA': 'antofagasta',
                        'CALAMA': 'calama',
                        'IQUIQUE': 'iquique',
                        'CONCEPCION': 'concepcion'
                    }
                    
                    username_sucursal = sucursal_map.get(sucursal)
                    if username_sucursal:
                        try:
                            usuario_sucursal = User.objects.get(username=username_sucursal)
                            ticket.jefe_bodega = usuario_sucursal
                            ticket.sucursal = sucursal
                            ticket.estado = 'asignado_jefe_bodega'
                            accion = f'Devolución APROBADA - Asignado a {usuario_sucursal.get_full_name() or usuario_sucursal.username} ({sucursal})'
                        except User.DoesNotExist:
                            messages.error(request, f'ERROR: Usuario {username_sucursal} no existe. Crea el usuario primero.')
                            return redirect('recepcion_jesus', ticket_id=ticket_id)
                    else:
                        messages.error(request, 'Sucursal no válida')
                        return redirect('recepcion_jesus', ticket_id=ticket_id)
                else:
                    messages.error(request, 'Debe seleccionar una sucursal')
                    return redirect('recepcion_jesus', ticket_id=ticket_id)
        
        ticket.save()
        
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=user,
            accion=accion,
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
    return render(request, 'inventario/recepcion_jesus.html', {
        'ticket': ticket,
        'jefes_bodega': jefes_bodega
    })

@login_required
def asignacion_responsable(request, ticket_id):
    """Asigna responsable según ubicación"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        es_santiago = request.POST.get('es_santiago') == 'si'
        comentario = request.POST.get('comentario', '')
        
        # Obtener usuario actual o usar admin por defecto
        user = request.user if request.user.is_authenticated else User.objects.get(username='admin')
        
        ticket.es_santiago = es_santiago
        
        if es_santiago:
            ticket.estado = 'asignado_leo'
            accion = 'Asignado a Leo Figueroa (Santiago)'
        else:
            ticket.estado = 'asignado_jefe_bodega'
            accion = 'Asignado a Jefe de Bodega (Otras ubicaciones)'
        
        ticket.save()
        
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=user,
            accion=accion,
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
    return render(request, 'inventario/asignacion_responsable.html', {'ticket': ticket})

@login_required
def gestion_jefe_bodega(request, ticket_id):
    """Jefe de bodega evalúa si proveedor recibe local"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        recibe_local = request.POST.get('proveedor_recibe_local') == 'si'
        comentario = request.POST.get('comentario', '')
        
        user = request.user if request.user.is_authenticated else User.objects.get(username='admin')
        
        ticket.proveedor_recibe_local = recibe_local
        
        if recibe_local:
            ticket.estado = 'gestionando_devolucion'
            accion = 'Proveedor recibe local - Gestionando devolución'
        else:
            # Asignar automáticamente a Leo Figueroa para envío a Santiago
            try:
                leo = User.objects.get(username='leo_figueroa')
                ticket.leo_figueroa = leo
                ticket.estado = 'asignado_leo'
                accion = 'Envío a Santiago requerido - Asignado a Leo Figueroa'
            except User.DoesNotExist:
                messages.error(request, 'ERROR: Usuario leo_figueroa no existe. Crea el usuario primero.')
                return redirect('gestion_jefe_bodega', ticket_id=ticket_id)
        
        ticket.save()
        
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=user,
            accion=accion,
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
    return render(request, 'inventario/gestion_jefe_bodega.html', {'ticket': ticket})

@login_required
def gestion_leo(request, ticket_id):
    """Leo Figueroa coordina entrega con proveedor"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        accion_realizada = request.POST.get('accion')
        comentario = request.POST.get('comentario', '')
        
        # Obtener usuario actual o usar admin por defecto
        user = request.user if request.user.is_authenticated else User.objects.get(username='admin')
        
        if accion_realizada == 'cerrar':
            ticket.estado = 'cerrado'
            ticket.fecha_cierre = timezone.now()
            accion = 'Ticket cerrado por Leo Figueroa'
        
        ticket.save()
        
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=user,
            accion=accion,
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
    return render(request, 'inventario/gestion_leo.html', {'ticket': ticket})

@login_required
def cerrar_ticket_bodega(request, ticket_id):
    """Cierre de ticket por jefe de bodega"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    if request.method == 'POST':
        comentario = request.POST.get('comentario', '')
        
        # Obtener usuario actual o usar admin por defecto
        user = request.user if request.user.is_authenticated else User.objects.get(username='admin')
        
        ticket.estado = 'cerrado'
        ticket.fecha_cierre = timezone.now()
        ticket.save()
        
        HistorialTicket.objects.create(
            ticket=ticket,
            usuario=user,
            accion='Devolución gestionada y ticket cerrado',
            comentario=comentario
        )
        
        return redirect('lista_tickets')
    
    return render(request, 'inventario/cerrar_ticket_bodega.html', {'ticket': ticket})

@login_required
def tickets_cerrados(request):
    """Vista para mostrar tickets cerrados (historial)"""
    user = request.user
    
    if puede_ver_todos_tickets(user):
        tickets = Ticket.objects.filter(estado='cerrado').order_by('-fecha_cierre')
    elif es_operativo(user):
        tickets = Ticket.objects.filter(
            models.Q(jesus_jara=user) | 
            models.Q(leo_figueroa=user) | 
            models.Q(jefe_bodega=user),
            estado='cerrado'
        ).distinct().order_by('-fecha_cierre')
    else:
        tickets = Ticket.objects.filter(creado_por=user, estado='cerrado').order_by('-fecha_cierre')
    
    return render(request, 'inventario/tickets_cerrados.html', {'tickets': tickets})

@login_required
def notificaciones_fernanda(request):
    """Vista de notificaciones de tickets rechazados para Fernanda"""
    tickets = Ticket.objects.filter(
        fernanda_seyler=request.user,
        notificacion_vista=False
    ).order_by('-fecha_cierre')
    
    return render(request, 'inventario/notificaciones_fernanda.html', {'tickets': tickets})

@login_required
def marcar_notificacion_vista(request, ticket_id):
    """Marca una notificación como vista"""
    ticket = get_object_or_404(Ticket, id=ticket_id, fernanda_seyler=request.user)
    ticket.notificacion_vista = True
    ticket.save()
    messages.success(request, f'Ticket #{ticket.id} marcado como revisado')
    return redirect('notificaciones_fernanda')