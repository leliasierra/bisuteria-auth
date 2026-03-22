from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

title = doc.add_heading("API Autenticación - Documentación de Servicios", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("Versión: 1.0.0")
doc.add_paragraph("Fecha: 2026-03-22")
doc.add_paragraph()

doc.add_heading("Descripción General", level=1)
doc.add_paragraph(
    "API REST para autenticación de usuarios. Permite registrar nuevos usuarios "
    "e iniciar sesión con validación mediante Zod y autenticación JWT."
)

doc.add_heading("Base URL", level=1)
doc.add_paragraph("http://localhost:3000")

doc.add_heading("AUTENTICACIÓN", level=1)
doc.add_paragraph(
    "La API utiliza autenticación JWT (JSON Web Token). "
    "Permite el registro de nuevos usuarios y el inicio de sesión."
)

doc.add_heading("Usuarios Predeterminados", level=2)
doc.add_paragraph("admin / admin123")
doc.add_paragraph("vendedor / vendedor123")

doc.add_heading("AUTH - LOGIN", level=1)
doc.add_paragraph("Inicia sesión y devuelve un token JWT.")

p = doc.add_paragraph()
p.add_run("curl:").bold = True
doc.add_paragraph("curl -X POST http://localhost:3000/api/auth/login \\")
doc.add_paragraph('  -H "Content-Type: application/json" \\')
doc.add_paragraph('  -d \'{"username":"admin","password":"admin123"}\'')

p = doc.add_paragraph()
p.add_run("Postman (JSON):").bold = True
doc.add_paragraph("POST http://localhost:3000/api/auth/login")
doc.add_paragraph("Body (raw, JSON):")
doc.add_paragraph('{"username":"admin","password":"admin123"}')

p = doc.add_paragraph()
p.add_run("Respuesta exitosa:").bold = True
doc.add_paragraph("200 OK")
doc.add_paragraph(
    '{"message":"Autenticación exitosa","token":"eyJhbGciOiJIUzI1NiIs...","user":{"id":1,"username":"admin"}}'
)

p = doc.add_paragraph()
p.add_run("Error (credenciales inválidas):").bold = True
doc.add_paragraph('401: {"error":"Credenciales inválidas"}')

p = doc.add_paragraph()
p.add_run("Error (campos requeridos):").bold = True
doc.add_paragraph('400: {"error":"Usuario y contraseña son requeridos"}')

doc.add_heading("AUTH - REGISTER", level=1)
doc.add_paragraph("Registra un nuevo usuario y devuelve un token JWT.")

p = doc.add_paragraph()
p.add_run("curl:").bold = True
doc.add_paragraph("curl -X POST http://localhost:3000/api/auth/register \\")
doc.add_paragraph('  -H "Content-Type: application/json" \\')
doc.add_paragraph('  -d \'{"username":"nuevousuario","password":"password123"}\'')

p = doc.add_paragraph()
p.add_run("Postman (JSON):").bold = True
doc.add_paragraph("POST http://localhost:3000/api/auth/register")
doc.add_paragraph("Body (raw, JSON):")
doc.add_paragraph('{"username":"nuevousuario","password":"password123"}')

p = doc.add_paragraph()
p.add_run("Respuesta exitosa:").bold = True
doc.add_paragraph("201 Created")
doc.add_paragraph(
    '{"message":"Usuario registrado exitosamente","token":"eyJhbGciOiJIUzI1Ni...","user":{"id":3,"username":"nuevousuario"}}'
)

p = doc.add_paragraph()
p.add_run("Error (usuario ya existe):").bold = True
doc.add_paragraph('409: {"error":"El usuario ya existe"}')

p = doc.add_paragraph()
p.add_run("Error (validación):").bold = True
doc.add_paragraph(
    '400: {"error":[{"path":["username"],"message":"El usuario debe tener al menos 3 caracteres"}]}'
)

doc.add_heading("CÓDIGOS DE RESPUESTA", level=1)

table_codes = doc.add_table(rows=6, cols=2)
table_codes.style = "Table Grid"
table_codes.rows[0].cells[0].text = "Código"
table_codes.rows[0].cells[1].text = "Descripción"
table_codes.rows[1].cells[0].text = "200 OK"
table_codes.rows[1].cells[1].text = "Autenticación exitosa"
table_codes.rows[2].cells[0].text = "201 Created"
table_codes.rows[2].cells[1].text = "Usuario registrado exitosamente"
table_codes.rows[3].cells[0].text = "400 Bad Request"
table_codes.rows[3].cells[1].text = "Error de validación o campos requeridos"
table_codes.rows[4].cells[0].text = "401 Unauthorized"
table_codes.rows[4].cells[1].text = "Credenciales inválidas"
table_codes.rows[5].cells[0].text = "409 Conflict"
table_codes.rows[5].cells[1].text = "El usuario ya existe"

doc.add_paragraph()

doc.add_heading("ESQUEMAS DE VALIDACIÓN", level=1)

doc.add_heading("User (para login/register)", level=2)
table_user = doc.add_table(rows=3, cols=3)
table_user.style = "Table Grid"
hdr_user = table_user.rows[0].cells
hdr_user[0].text = "Campo"
hdr_user[1].text = "Tipo"
hdr_user[2].text = "Descripción"
user_data = [
    ("username", "string", "Usuario (mínimo 3 caracteres, requerido)"),
    ("password", "string", "Contraseña (mínimo 6 caracteres, requerido)"),
]
for i, (field, tipo, desc) in enumerate(user_data):
    row_cells = table_user.rows[i].cells
    row_cells[0].text = field
    row_cells[1].text = tipo
    row_cells[2].text = desc

doc.add_paragraph()

doc.add_heading("EJECUTAR EL SERVIDOR", level=1)
p = doc.add_paragraph()
p.add_run("Desarrollo (con auto-reload):").bold = True
doc.add_paragraph("npm run dev")
p = doc.add_paragraph()
p.add_run("Producción:").bold = True
doc.add_paragraph("npm start")

doc.save("API_Autenticacion_Documentacion.docx")
print("Documento creado: API_Autenticacion_Documentacion.docx")
