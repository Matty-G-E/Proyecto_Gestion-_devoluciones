from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .permissions import puede_gestionar_usuarios
from .models import PerfilUsuario

@login_required
def gestionar_usuarios(request):
    if not puede_gestionar_usuarios(request.user):
        messages.error(request, 'No tienes permiso para acceder a esta sección')
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        tipo_usuario = request.POST.get('tipo_usuario', 'usuario')
        cargo = request.POST.get('cargo', '')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, f'El usuario {username} ya existe')
        else:
            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password
            )
            PerfilUsuario.objects.create(
                usuario=user,
                tipo_usuario=tipo_usuario,
                cargo=cargo if cargo else None
            )
            messages.success(request, f'Usuario {first_name} {last_name} creado exitosamente como {dict(PerfilUsuario.TIPO_CHOICES)[tipo_usuario]}')
            return redirect('gestionar_usuarios')
    
    usuarios = User.objects.all().order_by('username')
    return render(request, 'inventario/gestionar_usuarios.html', {'usuarios': usuarios})

@login_required
def editar_usuario(request, user_id):
    if not puede_gestionar_usuarios(request.user):
        messages.error(request, 'No tienes permiso para acceder a esta sección')
        return redirect('dashboard')
    
    usuario = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        tipo_usuario = request.POST.get('tipo_usuario')
        cargo = request.POST.get('cargo', '')
        
        if hasattr(usuario, 'perfil'):
            usuario.perfil.tipo_usuario = tipo_usuario
            usuario.perfil.cargo = cargo if cargo else None
            usuario.perfil.save()
        else:
            PerfilUsuario.objects.create(
                usuario=usuario, 
                tipo_usuario=tipo_usuario,
                cargo=cargo if cargo else None
            )
        
        messages.success(request, f'Perfil de {usuario.get_full_name()} actualizado a {dict(PerfilUsuario.TIPO_CHOICES)[tipo_usuario]}')
        return redirect('gestionar_usuarios')
    
    return render(request, 'inventario/editar_usuario.html', {'usuario': usuario})
