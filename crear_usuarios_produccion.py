"""
Script para crear usuarios necesarios en producción
Ejecutar con: python manage.py shell < crear_usuarios_produccion.py
"""

from django.contrib.auth.models import User
from inventario.models import PerfilUsuario

print("=" * 60)
print("CREANDO USUARIOS NECESARIOS PARA EL SISTEMA")
print("=" * 60)

# Usuarios operativos necesarios
usuarios_operativos = [
    {
        'username': 'leo_figueroa',
        'first_name': 'Leo',
        'last_name': 'Figueroa',
        'password': 'Leo2024!',
        'cargo': 'Encargado Santiago'
    },
    {
        'username': 'fernanda_seyler',
        'first_name': 'Fernanda',
        'last_name': 'Seyler',
        'password': 'Fernanda2024!',
        'cargo': 'Supervisora'
    },
    {
        'username': 'antofagasta',
        'first_name': 'Jefe',
        'last_name': 'Antofagasta',
        'password': 'Anto2024!',
        'cargo': 'Jefe de Bodega'
    },
    {
        'username': 'calama',
        'first_name': 'Jefe',
        'last_name': 'Calama',
        'password': 'Calama2024!',
        'cargo': 'Jefe de Bodega'
    },
    {
        'username': 'iquique',
        'first_name': 'Jefe',
        'last_name': 'Iquique',
        'password': 'Iquique2024!',
        'cargo': 'Jefe de Bodega'
    },
    {
        'username': 'concepcion',
        'first_name': 'Jefe',
        'last_name': 'Concepción',
        'password': 'Conce2024!',
        'cargo': 'Jefe de Bodega'
    },
]

# Usuario de recepción
usuario_recepcion = {
    'username': 'jesus_recepcion',
    'first_name': 'Jesús',
    'last_name': 'Recepción',
    'password': 'Jesus2024!',
    'cargo': 'Recepción'
}

print("\n📦 Creando usuarios operativos...")
for datos in usuarios_operativos:
    try:
        if User.objects.filter(username=datos['username']).exists():
            print(f"⚠️  Usuario {datos['username']} ya existe, saltando...")
            continue
        
        user = User.objects.create_user(
            username=datos['username'],
            password=datos['password'],
            first_name=datos['first_name'],
            last_name=datos['last_name']
        )
        
        PerfilUsuario.objects.create(
            usuario=user,
            tipo_usuario='operativo',
            cargo=datos['cargo']
        )
        
        print(f"✅ Usuario {datos['username']} creado exitosamente")
        print(f"   Contraseña: {datos['password']}")
        
    except Exception as e:
        print(f"❌ Error creando {datos['username']}: {str(e)}")

print("\n📨 Creando usuario de recepción...")
try:
    if User.objects.filter(username=usuario_recepcion['username']).exists():
        print(f"⚠️  Usuario {usuario_recepcion['username']} ya existe")
    else:
        user = User.objects.create_user(
            username=usuario_recepcion['username'],
            password=usuario_recepcion['password'],
            first_name=usuario_recepcion['first_name'],
            last_name=usuario_recepcion['last_name']
        )
        
        PerfilUsuario.objects.create(
            usuario=user,
            tipo_usuario='operativo',
            cargo=usuario_recepcion['cargo']
        )
        
        print(f"✅ Usuario {usuario_recepcion['username']} creado exitosamente")
        print(f"   Contraseña: {usuario_recepcion['password']}")
        
except Exception as e:
    print(f"❌ Error creando {usuario_recepcion['username']}: {str(e)}")

print("\n" + "=" * 60)
print("RESUMEN DE USUARIOS CREADOS")
print("=" * 60)
print("\n🔐 IMPORTANTE: Cambiar estas contraseñas después del primer login\n")

print("Usuarios Operativos:")
for datos in usuarios_operativos:
    print(f"  • {datos['username']}: {datos['password']}")

print(f"\nUsuario Recepción:")
print(f"  • {usuario_recepcion['username']}: {usuario_recepcion['password']}")

print("\n" + "=" * 60)
print("✨ Proceso completado")
print("=" * 60)
