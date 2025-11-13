from http.client import HTTPException
from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from typing import Optional
import shutil
import os

from conexion_bd import get_db_connection, close_db_connection

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key="mi_clave_ultra_secreta_123456")

templates = Jinja2Templates(directory="../Frontend")

# ─────────────────────────────────────────────────────────────
# RUTAS GENERALES
# ─────────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def pagina_inicio(request: Request):
    return templates.TemplateResponse("landing_page.html", {"request": request})

@app.get("/inicio", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("landing_page.html", {"request": request})

@app.get("/serv_terapia", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_terapia.html", {"request": request})

@app.get("/requisitos_especiales", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("requisitos_analisis.html", {"request": request})

@app.get("/servicios_terapia", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_terapia.html", {"request": request})

@app.get("/implementos", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_implementos.html", {"request": request})

@app.get("/nutricionales", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_alimentos.html", {"request": request})

@app.get("/advertencia", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("advertencia.html", {"request": request})

@app.get("/anuncio", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("Anuncio.html", {"request": request})

@app.get("/anuncio_2", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("anuncio_2.html", {"request": request})



# ─────────────────────────────────────────────────────────────
# LANDING PAGE
# ─────────────────────────────────────────────────────────────

# -- Barra de navegacion -- ─────────────────────────────────────────────────────────────



@app.get("/servicios", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("servicios.html", {"request": request})

@app.get("/fisiobot", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("Fisio_AI.html", {"request": request})

@app.get("/contacto", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("info_contacto.html", {"request": request})

@app.get("/login", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/registro", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("registro.html", {"request": request})

# -- Main Page -- ─────────────────────────────────────────────────────────────
@app.get("/servicios", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("servicios.html", {"request": request})

@app.get("/cita", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("cita.html", {"request": request})

# -- Servicios -- ─────────────────────────────────────────────────────────────

@app.get("/servicios_terapeuticos", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_terapia.html", {"request": request})

@app.get("/servicios_alimenticios", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_alimentos.html", {"request": request})
    
@app.get("/servicios_implementos", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("serv_implementos.html", {"request": request})

# -- AI seccion -- ─────────────────────────────────────────────────────────────

@app.get("/Fisiobot", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("fisiobot.html", {"request": request})

@app.get("/contacto", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("info_contacto.html", {"request": request})

@app.get("/analisis", response_class=HTMLResponse)
def pagina_servicios(request: Request):
    return templates.TemplateResponse("analisis_previo.html", {"request": request})


# ─────────────────────────────────────────────────────────────
# lOGIN Y REGISTRO
# ─────────────────────────────────────────────────────────────


@app.get("/registro_user", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("registro.html", {"request": request})

@app.get("/inicio", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("landing_page.html", {"request": request})

@app.get("/login_user", response_class=HTMLResponse)
def pagina_servicios_terapeuticos(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})



# ─────────────────────────────────────────────────────────────
# RESTFULL API PARA REGISTRO DE USUARIOS
# ─────────────────────────────────────────────────────────────


@app.post("/registro_usuario")
async def registrar_usuario(
    request: Request,
    fullname: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...),
    # patient_type: str = Form(...),
    id_number: str = Form(...),
    medical_file: Optional[UploadFile] = File(None)
):
    # Validar contraseñas
    if password != confirm_password:
        return templates.TemplateResponse(
            "registro.html",
            {"request": request, "error": "Las contraseñas no coinciden."}
        )

    # Guardar el archivo médico si se adjunta
    file_path = None
    if medical_file:
        upload_dir = "uploads/medical_files"
        os.makedirs(upload_dir, exist_ok=True)
        file_path = f"{upload_dir}/{medical_file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(medical_file.file, buffer)

    # Conexión a la base de datos
    conn = get_db_connection()
    if conn is None:
        return templates.TemplateResponse(
            "registro.html",
            {"request": request, "error": "Error al conectar con la base de datos."}
        )

    try:
        with conn.cursor() as cursor:
            sql = """
            INSERT INTO usuario (nombre_completo, correo, telefono, contraseña, contraseña_confirmada, ID, historial_medico)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                fullname,
                email,
                phone,
                password,
                confirm_password,
                #patient_type,
                id_number,
                file_path
            ))
            conn.commit()

        close_db_connection(conn)

        # Redirigir al login tras registro exitoso
        return RedirectResponse(url="/login_user", status_code=303)

    except Exception as e:
        print(f"Error al registrar usuario: {e}")
        close_db_connection(conn)
        return templates.TemplateResponse(
            "registro.html",
            {"request": request, "error": "Hubo un error al guardar los datos."}
        )
    

@app.post("/validar_acceso", response_class=HTMLResponse)
async def validar_acceso(request: Request, correo: str = Form(...), contraseña: str = Form(...)):
    conn = get_db_connection()
    if not conn:
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error_message": "Error de conexión con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            query = "SELECT * FROM usuario WHERE correo = %s"
            cursor.execute(query, (correo,))
            user = cursor.fetchone()

            if not user:
                return templates.TemplateResponse("login.html", {
                    "request": request,
                    "error_message": "El correo no está registrado."
                })

            if user["contraseña"] != contraseña:
                return templates.TemplateResponse("login.html", {
                    "request": request,
                    "error_message": "Contraseña incorrecta."
                })

            # ✅ Inicio de sesión exitoso (mostrar mensaje, sin redirigir)
        

            return templates.TemplateResponse(".html", {
                "request": request,
                "su ccess_message": f"¡Bienvenido, Has iniciado sesión correctamente."
            })
    except Exception as e:
        print(f"Error en el login: {e}")
        return templates.TemplateResponse("/inicio", {
            "request": request,
            "error_message": "Error interno del servidor."
        })

    finally:
        close_db_connection(conn)


# ─────────────────────────────────────────────────────────────
# RESTFULL API PARA SERVICIOS
# ─────────────────────────────────────────────────────────────
@app.get("/servicio/{codigo}", response_class=HTMLResponse)
async def detalle_servicio(request: Request, codigo: str):
    conn = get_db_connection()  # Conexión a la BD
    if not conn:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "mensaje": "Error al conectar con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            query = "SELECT * FROM servicio_terapia WHERE codigo = %s"
            cursor.execute(query, (codigo,))
            servicio = cursor.fetchone()

        if not servicio:
            return templates.TemplateResponse("error.html", {
                "request": request,
                "mensaje": "Servicio no encontrado."
            })

        return templates.TemplateResponse("detalle_servicio.html", {
            "request": request,
            "servicio": servicio
        })

    except Exception as e:
        print(f"Error al obtener el servicio: {e}")
        return templates.TemplateResponse("error.html", {
            "request": request,
            "mensaje": "Error interno del servidor."
        })

    finally:
        close_db_connection(conn)


@app.get("/nutricion/{codigo}", response_class=HTMLResponse)
async def detalle_nutricion(request: Request, codigo: str):
    conn = get_db_connection()
    if not conn:
        return templates.TemplateResponse("serv_alimentos.html", {
            "request": request,
            "mensaje": "Error al conectar con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            query = "SELECT * FROM servicio_nutricion WHERE codigo = %s"
            cursor.execute(query, (codigo,))
            servicio = cursor.fetchone()

        if not servicio:
            return templates.TemplateResponse("serv_alimentos.html", {
                "request": request,
                "mensaje": "Servicio no encontrado."
            })

        return templates.TemplateResponse("detalle_nutricion.html", {
            "request": request,
            "servicio_nutricion": servicio  
        })

    except Exception as e:
        print(f"Error al obtener el servicio: {e}")
        return templates.TemplateResponse("serv_alimentos.html", {
            "request": request,
            "mensaje": "Error interno del servidor."
        })

    finally:
        close_db_connection(conn)

@app.get("/implementos/{codigo}", response_class=HTMLResponse)
async def detalle_implementos(request: Request, codigo: str):
    conn = get_db_connection()
    if not conn:
        return templates.TemplateResponse("serv_implementos.html", {
            "request": request,
            "mensaje": "Error al conectar con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            query = "SELECT * FROM servicio_implementos WHERE codigo = %s"
            cursor.execute(query, (codigo,))
            servicio = cursor.fetchone()

        if not servicio:
            return templates.TemplateResponse("serv_implementos.html", {
                "request": request,
                "mensaje": "Implemento no encontrado."
            })

        return templates.TemplateResponse("detalle_implementos.html", {
            "request": request,
            "servicio_implementos": servicio
        })

    except Exception as e:
        print(f"Error al obtener el implemento: {e}")
        return templates.TemplateResponse("serv_implementos.html", {
            "request": request,
            "mensaje": "Error interno del servidor."
        })

    finally:
        close_db_connection(conn)




# ─────────────────────────────────────────────────────────────
# RESTFULL API PARA CITAS
# ─ ────────────────────────────────────────────────────────────

@app.post("/info_cita", response_class=HTMLResponse)
async def crear_cita(
    request: Request,
    servicio: str = Form(...),
    terapeuta_designado: str = Form(...),
    nombre_paciente: str = Form(...),
    telefono: int = Form(...),
    correo: str = Form(...),
    fecha_cita: str = Form(...),
    hora_cita: str = Form(...),
    tipo_pago: str = Form(...),
    notas_adicionales: str = Form(None)
):
    conn = get_db_connection()
    if not conn:
        return templates.TemplateResponse("cita.html", {
            "request": request,
            "error_message": "Error de conexión con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            # Verificar si el paciente ya tiene una cita
            check_query = "SELECT nombre_paciente FROM cita WHERE nombre_paciente = %s"
            cursor.execute(check_query, (nombre_paciente,))
            if cursor.fetchone():
                return templates.TemplateResponse("cita.html", {
                    "request": request,
                    "error_message": "Ya existe una cita registrada para este paciente."
                })
            
            # Insertar en la tabla cita
            insert_query = """
            INSERT INTO cita (
                servicio, terapeuta_designado, nombre_paciente, telefono, 
                correo, fecha_cita, hora_cita, notas_adicionales, tipo_pago
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            cursor.execute(insert_query, (
                servicio,
                terapeuta_designado,
                nombre_paciente,
                telefono,
                correo,
                fecha_cita,
                hora_cita,
                notas_adicionales or "",
                tipo_pago
            ))
            
            conn.commit()
            
            return templates.TemplateResponse("cita", {
                "request": request,
                "success_message": f"¡Cita agendada exitosamente para {nombre_paciente}! Servicio: {servicio}"
            })
            
    except Exception as e:
        print(f"Error al crear cita: {e}")
        return templates.TemplateResponse("cita.html", {
            "request": request,
            "error_message": "Error interno del servidor al agendar la cita."
        })

    finally:
        close_db_connection(conn)


@app.post("/acudiente", response_class=HTMLResponse)
async def crear_acudiente(
    request: Request,
    nombre_completo: str = Form(...),
    ID: int = Form(...),
    telefono: int = Form(...),
    correo: str = Form(None),
    dirrecion: str = Form(None)
):
    conn = get_db_connection()
    if not conn:
        return templates.TemplateResponse("cita.html", {
            "request": request,
            "error_message": "Error de conexión con la base de datos."
        })

    try:
        with conn.cursor() as cursor:
            # Verificar si el ID ya existe
            check_query = "SELECT ID FROM acudiente WHERE ID = %s"
            cursor.execute(check_query, (ID,))
            if cursor.fetchone():
                return templates.TemplateResponse("cita.html", {
                    "request": request,
                    "error_message": "Ya existe un acudiente registrado con este ID."
                })
            
            # Insertar en la tabla acudiente
            insert_query = """
            INSERT INTO acudiente (
                nombre_completo, ID, telefono, correo, dirrecion
            ) VALUES (%s, %s, %s, %s, %s)
            """
            
            cursor.execute(insert_query, (
                nombre_completo,
                ID,
                telefono,
                correo or "",
                dirrecion or ""
            ))
            
            conn.commit()
            
            return templates.TemplateResponse("cita.html", {
                "request": request,
                "success_message": f"Acudiente {nombre_completo} registrado exitosamente."
            })
            
    except Exception as e:
        print(f"Error al registrar acudiente: {e}")
        return templates.TemplateResponse("cita.html", {
            "request": request,
            "error_message": "Error interno del servidor al registrar el acudiente."
        })

    finally:
        close_db_connection(conn)