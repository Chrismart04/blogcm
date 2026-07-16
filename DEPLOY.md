# Despliegue en PythonAnywhere — blog_enterprise (Django 4.2)

Repositorio (público): https://github.com/Chrismart04/blogcm

Sustituye `TU_USUARIO` por tu usuario real de PythonAnywhere en todos los pasos.

---

## 1. Consola Bash (pestaña "Consoles" → "Bash")

```bash
# Clonar el proyecto
git clone https://github.com/Chrismart04/blogcm.git
cd blogcm

# Crear el virtualenv (Python 3.10) e instalar dependencias
mkvirtualenv --python=/usr/bin/python3.10 blogcm-venv
pip install -r requirements.txt

# Preparar la base de datos y los estáticos
python manage.py migrate
python manage.py collectstatic --noinput

# Crear el usuario administrador
python manage.py createsuperuser
```

> El `virtualenv` queda en `/home/TU_USUARIO/.virtualenvs/blogcm-venv`.

---

## 2. Crear la web (pestaña "Web")

1. **Add a new web app** → **Manual configuration** → **Python 3.10**.
2. En la sección **Code**:
   - **Source code:** `/home/TU_USUARIO/blogcm`
   - **Working directory:** `/home/TU_USUARIO/blogcm`
3. En **Virtualenv**: escribe `/home/TU_USUARIO/.virtualenvs/blogcm-venv`

---

## 3. Archivo WSGI

En la pestaña **Web**, abre el enlace **"WSGI configuration file"** y reemplaza
TODO su contenido por el de [`deploy/pythonanywhere_wsgi.py`](deploy/pythonanywhere_wsgi.py)
(recuerda cambiar `TU_USUARIO`). Guarda.

---

## 4. Archivos estáticos y media (pestaña "Web" → sección "Static files")

| URL         | Directory                              |
|-------------|----------------------------------------|
| `/static/`  | `/home/TU_USUARIO/blogcm/staticfiles`  |
| `/media/`   | `/home/TU_USUARIO/blogcm/media`        |

---

## 5. Reload

Pulsa el botón verde **Reload** en la parte superior de la pestaña Web y abre
`https://TU_USUARIO.pythonanywhere.com`.

---

## Actualizaciones futuras

```bash
cd ~/blogcm
git pull
workon blogcm-venv
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```
Y pulsa **Reload** en la pestaña Web.
