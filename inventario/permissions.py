from django.contrib.auth.models import User

# Usuarios con acceso total (Administradores)
ADMIN_USERS = ['eduardo_galvez', 'fernanda_seyler', 'franco_pierattini']

# Usuarios operativos del flujo
OPERATIVO_USERS = ['jesus_jara', 'leo_figueroa']

def es_admin(user):
    """Verifica si el usuario es administrador"""
    if hasattr(user, 'perfil'):
        return user.perfil.tipo_usuario == 'admin'
    return user.is_superuser or user.username in ADMIN_USERS

def es_operativo(user):
    """Verifica si el usuario es operativo del flujo"""
    if hasattr(user, 'perfil'):
        return user.perfil.tipo_usuario == 'operativo'
    return user.username in OPERATIVO_USERS

def es_usuario(user):
    """Verifica si el usuario es usuario regular (solo crea tickets)"""
    if hasattr(user, 'perfil'):
        return user.perfil.tipo_usuario == 'usuario'
    return not es_admin(user) and not es_operativo(user)

def puede_ver_todos_tickets(user):
    """Verifica si el usuario puede ver todos los tickets"""
    if user.username == 'jesus_jara':
        return True
    return es_admin(user)

def puede_gestionar_usuarios(user):
    """Verifica si el usuario puede gestionar usuarios"""
    return es_admin(user)
