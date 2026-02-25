# 🚀 GUÍA DE DESPLIEGUE EN PYTHONANYWHERE

## 📋 REQUISITOS PREVIOS
- Cuenta en PythonAnywhere (https://www.pythonanywhere.com)
- Cuenta gratuita permite 1 aplicación web
- Tu proyecto Django funcionando localmente

---

## 🔧 PASO 1: PREPARAR EL PROYECTO LOCALMENTE

### 1.1 Verificar archivos creados
✅ requirements.txt
✅ .gitignore
✅ settings_production.py

### 1.2 Crear repositorio Git (si no existe)
```bash
cd "c:\Users\jpere\OneDrive - Comercial e Industrial Nova Seguridad Limitada\Escritorio\Proyecto_Franco_PieratinniV1"
git init
git add .
git commit -m "Preparar proyecto para despliegue"
```

### 1.3 Subir a GitHub
1. Crear repositorio en GitHub (https://github.com/new)
2. Ejecutar:
```bash
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git branch -M main
git push -u origin main
```

---

## 🌐 PASO 2: CONFIGURAR PYTHONANYWHERE

### 2.1 Crear cuenta
1. Ir a https://www.pythonanywhere.com
2. Registrarse (cuenta gratuita)
3. Confirmar email

### 2.2 Abrir consola Bash
1. Dashboard → "Consoles" → "Bash"

---

## 📦 PASO 3: CLONAR Y CONFIGURAR PROYECTO

### 3.1 Clonar repositorio
```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

### 3.2 Crear entorno virtual
```bash
mkvirtualenv --python=/usr/bin/python3.10 miproyecto
```

### 3.3 Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3.4 Configurar base de datos
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 3.5 Recolectar archivos estáticos
```bash
python manage.py collectstatic --noinput
```

---

## 🔗 PASO 4: CONFIGURAR WEB APP

### 4.1 Crear Web App
1. Dashboard → "Web" → "Add a new web app"
2. Seleccionar "Manual configuration"
3. Seleccionar Python 3.10

### 4.2 Configurar Virtual Environment
En la sección "Virtualenv":
```
/home/TU_USUARIO/.virtualenvs/miproyecto
```

### 4.3 Configurar WSGI
1. Click en el archivo WSGI
2. Borrar todo el contenido
3. Pegar este código:

```python
import os
import sys

# Agregar el directorio del proyecto al path
path = '/home/TU_USUARIO/TU_REPOSITORIO'
if path not in sys.path:
    sys.path.append(path)

# Configurar Django settings
os.environ['DJANGO_SETTINGS_MODULE'] = 'proyecto.settings_production'

# Importar la aplicación WSGI
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### 4.4 Configurar archivos estáticos
En la sección "Static files":

| URL          | Directory                                              |
|--------------|--------------------------------------------------------|
| /static/     | /home/TU_USUARIO/TU_REPOSITORIO/staticfiles           |

---

## ⚙️ PASO 5: CONFIGURACIÓN FINAL

### 5.1 Editar settings_production.py
En PythonAnywhere, editar el archivo:
```bash
nano ~/TU_REPOSITORIO/proyecto/settings_production.py
```

Cambiar:
```python
ALLOWED_HOSTS = ['tu-usuario.pythonanywhere.com', 'localhost', '127.0.0.1']
```

Por tu usuario real de PythonAnywhere.

### 5.2 Crear usuarios necesarios
```bash
cd ~/TU_REPOSITORIO
python manage.py shell
```

```python
from django.contrib.auth.models import User
from inventario.models import PerfilUsuario

# Crear usuarios operativos
usuarios = [
    ('leo_figueroa', 'Leo', 'Figueroa'),
    ('fernanda_seyler', 'Fernanda', 'Seyler'),
    ('antofagasta', 'Jefe', 'Antofagasta'),
    ('calama', 'Jefe', 'Calama'),
    ('iquique', 'Jefe', 'Iquique'),
    ('concepcion', 'Jefe', 'Concepción'),
]

for username, first, last in usuarios:
    user = User.objects.create_user(username=username, password='cambiar123', first_name=first, last_name=last)
    PerfilUsuario.objects.create(usuario=user, tipo_usuario='operativo')
    print(f'✅ Usuario {username} creado')

exit()
```

### 5.3 Recargar aplicación
1. Ir a la pestaña "Web"
2. Click en botón verde "Reload TU_USUARIO.pythonanywhere.com"

---

## ✅ PASO 6: VERIFICAR DESPLIEGUE

### 6.1 Acceder a la aplicación
Ir a: https://tu-usuario.pythonanywhere.com

### 6.2 Verificar funcionalidades
- ✅ Login funciona
- ✅ Dashboard carga
- ✅ Crear ticket funciona
- ✅ Estilos CSS se ven correctamente
- ✅ Notificaciones funcionan

---

## 🔄 ACTUALIZAR LA APLICACIÓN

Cuando hagas cambios en el código:

```bash
# En PythonAnywhere Bash console
cd ~/TU_REPOSITORIO
git pull origin main
python manage.py migrate
python manage.py collectstatic --noinput
```

Luego recargar la aplicación desde la pestaña "Web".

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### Error 500
Ver logs en: Dashboard → Web → Log files → Error log

### Archivos estáticos no cargan
```bash
python manage.py collectstatic --noinput
```
Verificar configuración en "Static files"

### Base de datos no funciona
```bash
python manage.py migrate
```

### Cambios no se reflejan
Siempre recargar la aplicación después de cambios

---

## 📝 NOTAS IMPORTANTES

1. **Cuenta gratuita**: Limitada a 1 aplicación web
2. **Base de datos**: SQLite funciona bien para proyectos pequeños
3. **Archivos**: Se guardan en /home/TU_USUARIO/
4. **Logs**: Revisar siempre los logs en caso de errores
5. **Seguridad**: Cambiar SECRET_KEY en producción
6. **Contraseñas**: Cambiar contraseñas por defecto de usuarios

---

## 🔐 SEGURIDAD POST-DESPLIEGUE

1. Cambiar contraseña del superusuario
2. Cambiar contraseñas de usuarios operativos
3. Configurar SECRET_KEY único
4. Revisar ALLOWED_HOSTS
5. Mantener DEBUG=False

---

## 📞 SOPORTE

- Documentación PythonAnywhere: https://help.pythonanywhere.com/
- Foros: https://www.pythonanywhere.com/forums/
- Django Docs: https://docs.djangoproject.com/

---

## ✨ ¡LISTO!

Tu aplicación debería estar funcionando en:
**https://tu-usuario.pythonanywhere.com**
