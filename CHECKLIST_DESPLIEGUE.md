# ✅ CHECKLIST DE DESPLIEGUE - PYTHONANYWHERE

## ANTES DE EMPEZAR
- [ ] Proyecto funciona correctamente en local
- [ ] Cuenta de PythonAnywhere creada
- [ ] Cuenta de GitHub creada (opcional pero recomendado)

---

## PREPARACIÓN LOCAL
- [ ] Archivo `requirements.txt` creado
- [ ] Archivo `.gitignore` creado
- [ ] Archivo `settings_production.py` creado
- [ ] Repositorio Git inicializado
- [ ] Código subido a GitHub

---

## EN PYTHONANYWHERE

### Configuración Inicial
- [ ] Consola Bash abierta
- [ ] Repositorio clonado
- [ ] Entorno virtual creado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)

### Base de Datos
- [ ] Migraciones ejecutadas (`python manage.py migrate`)
- [ ] Superusuario creado (`python manage.py createsuperuser`)
- [ ] Usuarios operativos creados (script `crear_usuarios_produccion.py`)

### Archivos Estáticos
- [ ] Comando `collectstatic` ejecutado
- [ ] Ruta de static files configurada en Web App

### Web App
- [ ] Web App creada (Manual configuration, Python 3.10)
- [ ] Virtual environment configurado
- [ ] Archivo WSGI configurado
- [ ] ALLOWED_HOSTS actualizado con tu dominio
- [ ] Aplicación recargada

---

## VERIFICACIÓN POST-DESPLIEGUE
- [ ] Sitio carga correctamente
- [ ] Login funciona
- [ ] Dashboard se muestra
- [ ] Estilos CSS cargan
- [ ] Crear ticket funciona
- [ ] Asignaciones automáticas funcionan
- [ ] Notificaciones funcionan

---

## SEGURIDAD
- [ ] DEBUG = False en producción
- [ ] SECRET_KEY único generado
- [ ] Contraseñas de usuarios cambiadas
- [ ] Contraseña de superusuario segura

---

## USUARIOS NECESARIOS

### Operativos (tipo: operativo)
- [ ] leo_figueroa (Encargado Santiago)
- [ ] fernanda_seyler (Supervisora)
- [ ] antofagasta (Jefe Bodega)
- [ ] calama (Jefe Bodega)
- [ ] iquique (Jefe Bodega)
- [ ] concepcion (Jefe Bodega)
- [ ] jesus_recepcion (Recepción)

### Administrador
- [ ] Superusuario creado

---

## INFORMACIÓN IMPORTANTE

**URL de tu aplicación:**
https://TU_USUARIO.pythonanywhere.com

**Ubicación de archivos:**
/home/TU_USUARIO/TU_REPOSITORIO

**Logs de errores:**
Dashboard → Web → Log files → Error log

**Recargar aplicación:**
Dashboard → Web → Botón verde "Reload"

---

## COMANDOS ÚTILES

### Actualizar código
```bash
cd ~/TU_REPOSITORIO
git pull origin main
python manage.py migrate
python manage.py collectstatic --noinput
# Recargar aplicación desde Web tab
```

### Ver logs en tiempo real
```bash
tail -f /var/log/TU_USUARIO.pythonanywhere.com.error.log
```

### Acceder a shell de Django
```bash
cd ~/TU_REPOSITORIO
python manage.py shell
```

---

## SOPORTE
- Documentación: https://help.pythonanywhere.com/
- Foros: https://www.pythonanywhere.com/forums/

---

**Fecha de despliegue:** _______________
**Desplegado por:** _______________
**Notas adicionales:** _______________
