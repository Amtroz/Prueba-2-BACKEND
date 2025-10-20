import requests
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from datetime import date
API_URL = getattr(settings, "API_BASE", "http://localhost:4000/api/v1")
API_HEADERS = {"Clave-De-Autenticacion": getattr(settings, "API_KEY", "12345")}
def home(request):
    return render(request, "inventario/home.html")

#DOCENTES
def docentes(request):
    docentes = requests.get(f"{API_URL}/docentes", headers=API_HEADERS).json()
    docente = None
    form_action = "/docentes/agregar/"
    id = request.GET.get("editar")
    if id:
        docente = requests.get(f"{API_URL}/docentes/{id}", headers=API_HEADERS).json()
        form_action = f"/docentes/editar/{id}/"
    return render(request, "inventario/docentes.html", {
        "docentes": docentes,
        "docente": docente,
        "form_action": form_action
    })

@csrf_exempt
def agregar_docente(request):
    if request.method == "POST":
        nuevo = {
            "nombre": request.POST.get("nombre"),
            "rut": request.POST.get("rut"),
            "correo": request.POST.get("correo"),
            "asignatura": request.POST.get("asignatura")
        }
        requests.post(f"{API_URL}/docentes", json=nuevo, headers=API_HEADERS)
    return redirect("docentes")

@csrf_exempt
def editar_docente(request, id):
    if request.method == "POST":
        actualizado = {
            "nombre": request.POST.get("nombre"),
            "rut": request.POST.get("rut"),
            "correo": request.POST.get("correo"),
            "asignatura": request.POST.get("asignatura")
        }
        requests.put(f"{API_URL}/docentes/{id}", json=actualizado, headers=API_HEADERS)
    return redirect("docentes")

def eliminar_docente(request, id):
    requests.delete(f"{API_URL}/docentes/{id}", headers=API_HEADERS)
    return redirect("docentes")

#ESTUDIANTES
def estudiantes(request):
    estudiantes = requests.get(f"{API_URL}/estudiantes", headers=API_HEADERS).json()
    estudiante = None
    form_action = "/estudiantes/agregar/"
    id = request.GET.get("editar")
    if id:
        estudiante = requests.get(f"{API_URL}/estudiantes/{id}", headers=API_HEADERS).json()
        form_action = f"/estudiantes/editar/{id}/"
    return render(request, "inventario/estudiantes.html", {
        "estudiantes": estudiantes,
        "estudiante": estudiante,
        "form_action": form_action
    })

@csrf_exempt
def agregar_estudiante(request):
    if request.method == "POST":
        nuevo = {
            "nombre": request.POST.get("nombre"),
            "rut": request.POST.get("rut"),
            "curso": request.POST.get("curso"),
            "correo": request.POST.get("correo")
        }
        requests.post(f"{API_URL}/estudiantes", json=nuevo, headers=API_HEADERS)
    return redirect("estudiantes")

@csrf_exempt
def editar_estudiante(request, id):
    if request.method == "POST":
        actualizado = {
            "nombre": request.POST.get("nombre"),
            "rut": request.POST.get("rut"),
            "curso": request.POST.get("curso"),
            "correo": request.POST.get("correo")
        }
        requests.put(f"{API_URL}/estudiantes/{id}", json=actualizado, headers=API_HEADERS)
    return redirect("estudiantes")

def eliminar_estudiante(request, id):
    requests.delete(f"{API_URL}/estudiantes/{id}", headers=API_HEADERS)
    return redirect("estudiantes")

#SALAS
def salas(request):
    salas = requests.get(f"{API_URL}/salas", headers=API_HEADERS).json()
    sala = None
    form_action = "/salas/agregar/"
    id = request.GET.get("editar")
    if id:
        sala = requests.get(f"{API_URL}/salas/{id}", headers=API_HEADERS).json()
        form_action = f"/salas/editar/{id}/"
    return render(request, "inventario/salas.html", {
        "salas": salas,
        "sala": sala,
        "form_action": form_action
    })
@csrf_exempt
def agregar_sala(request):
    if request.method == "POST":
        nueva = {
            "nombre": request.POST.get("nombre"),
            "capacidad": int(request.POST.get("capacidad", 0)),
            "ubicacion": request.POST.get("ubicacion")
        }
        requests.post(f"{API_URL}/salas", json=nueva, headers=API_HEADERS)
    return redirect("salas")
@csrf_exempt
def editar_sala(request, id):
    if request.method == "POST":
        actualizada = {
            "nombre": request.POST.get("nombre"),
            "capacidad": int(request.POST.get("capacidad", 0)),
            "ubicacion": request.POST.get("ubicacion")
        }
        requests.put(f"{API_URL}/salas/{id}", json=actualizada, headers=API_HEADERS)
    return redirect("salas")

def eliminar_sala(request, id):
    requests.delete(f"{API_URL}/salas/{id}", headers=API_HEADERS)
    return redirect("salas")

#MATERIALES
def materiales(request):
    materiales = requests.get(f"{API_URL}/materiales", headers=API_HEADERS).json()
    material = None
    form_action = "/materiales/agregar/"
    id = request.GET.get("editar")
    if id:
        material = requests.get(f"{API_URL}/materiales/{id}", headers=API_HEADERS).json()
        form_action = f"/materiales/editar/{id}/"
    return render(request, "inventario/materiales.html", {
        "materiales": materiales,
        "material": material,
        "form_action": form_action
    })

@csrf_exempt
def agregar_material(request):
    if request.method == "POST":
        nuevo = {
            "nombre": request.POST.get("nombre"),
            "descripcion": request.POST.get("descripcion"),
            "cantidad": int(request.POST.get("cantidad", 0)),
            "disponible": True
        }
        requests.post(f"{API_URL}/materiales", json=nuevo, headers=API_HEADERS)
    return redirect("materiales")

@csrf_exempt
def editar_material(request, id):
    if request.method == "POST":
        actualizado = {
            "nombre": request.POST.get("nombre"),
            "descripcion": request.POST.get("descripcion"),
            "cantidad": int(request.POST.get("cantidad", 0)),
            "disponible": request.POST.get("disponible") == "on"
        }
        requests.put(f"{API_URL}/materiales/{id}", json=actualizado, headers=API_HEADERS)
    return redirect("materiales")

def eliminar_material(request, id):
    requests.delete(f"{API_URL}/materiales/{id}", headers=API_HEADERS)
    return redirect("materiales")

#PRESTAMOS
def prestamos(request):
    prestamos = requests.get(f"{API_URL}/prestamos", headers=API_HEADERS).json()
    materiales = requests.get(f"{API_URL}/materiales", headers=API_HEADERS).json()
    docentes = requests.get(f"{API_URL}/docentes", headers=API_HEADERS).json()
    estudiantes = requests.get(f"{API_URL}/estudiantes", headers=API_HEADERS).json()
    salas = requests.get(f"{API_URL}/salas", headers=API_HEADERS).json()
    prestamos_list = []
    for p in prestamos:
        p["material_nombre"] = next((m["nombre"] for m in materiales if m["id"] == p.get("material")), "Desconocido")
        p["docente_nombre"] = next((d["nombre"] for d in docentes if d["id"] == p.get("docente")), "Desconocido")
        p["estudiante_nombre"] = next((e["nombre"] for e in estudiantes if e["id"] == p.get("estudiante")), "Desconocido")
        p["sala_nombre"] = next((s["nombre"] for s in salas if s["id"] == p.get("sala")), "Desconocida")
        prestamos_list.append(p)
    prestamo = None
    form_action = "/prestamos/agregar/"
    id = request.GET.get("editar")
    if id:
        prestamo = requests.get(f"{API_URL}/prestamos/{id}", headers=API_HEADERS).json()
        form_action = f"/prestamos/editar/{id}/"
    return render(request, "inventario/prestamos.html", {
        "prestamos": prestamos_list,
        "prestamo": prestamo,
        "materiales": materiales,
        "docentes": docentes,
        "estudiantes": estudiantes,
        "salas": salas,
        "form_action": form_action
    })

@csrf_exempt
def agregar_prestamo(request):
    if request.method == "POST":
        nuevo = {
            "material": request.POST.get("material"),
            "docente": request.POST.get("docente"),
            "estudiante": request.POST.get("estudiante"),
            "sala": request.POST.get("sala"),
            "fecha": request.POST.get("fecha") or str(date.today()),
            "estado": "pendiente"
        }
        requests.post(f"{API_URL}/prestamos", json=nuevo, headers=API_HEADERS)
        material_id = request.POST.get("material")
        if material_id:
            material = requests.get(f"{API_URL}/materiales/{material_id}", headers=API_HEADERS).json()
            cantidad_actual = int(material.get("cantidad", 0))
            if cantidad_actual > 0:
                requests.put(
                    f"{API_URL}/materiales/{material_id}",
                    json={"cantidad": cantidad_actual - 1},
                    headers=API_HEADERS
                )
    return redirect("prestamos")

@csrf_exempt
def editar_prestamo(request, id):
    if request.method == "POST":
        actualizado = {
            "material": request.POST.get("material"),
            "docente": request.POST.get("docente"),
            "estudiante": request.POST.get("estudiante"),
            "sala": request.POST.get("sala"),
            "fecha": request.POST.get("fecha"),
            "estado": request.POST.get("estado")
        }
        requests.put(f"{API_URL}/prestamos/{id}", json=actualizado, headers=API_HEADERS)
    return redirect("prestamos")

@csrf_exempt
def eliminar_prestamo(request, id):
    prestamo = requests.get(f"{API_URL}/prestamos/{id}", headers=API_HEADERS).json()
    material_id = prestamo.get("material")
    requests.delete(f"{API_URL}/prestamos/{id}", headers=API_HEADERS)
    if material_id:
        material = requests.get(f"{API_URL}/materiales/{material_id}", headers=API_HEADERS).json()
        cantidad_actual = int(material.get("cantidad", 0))
        requests.put(
            f"{API_URL}/materiales/{material_id}",
            json={"cantidad": cantidad_actual + 1},
            headers=API_HEADERS
        )
    return redirect("prestamos")

#REPORTES
def reportes(request):
    reportes = requests.get(f"{API_URL}/reportes", headers=API_HEADERS).json()
    docentes = requests.get(f"{API_URL}/docentes", headers=API_HEADERS).json()
    for r in reportes:
        r["docente_nombre"] = next((d["nombre"] for d in docentes if d["id"] == r.get("docente")), "Sin docente")
    reporte = None
    form_action = "/reportes/agregar/"
    id = request.GET.get("editar")
    if id:
        reporte = requests.get(f"{API_URL}/reportes/{id}", headers=API_HEADERS).json()
        form_action = f"/reportes/editar/{id}/"
    return render(request, "inventario/reportes.html", {
        "reportes": reportes,
        "docentes": docentes,
        "reporte": reporte,
        "form_action": form_action
    })

@csrf_exempt
def agregar_reporte(request):
    if request.method == "POST":
        nuevo = {
            "descripcion": request.POST.get("descripcion"),
            "fecha": request.POST.get("fecha") or str(date.today()),
            "docente": request.POST.get("docente")
        }
        requests.post(f"{API_URL}/reportes", json=nuevo, headers=API_HEADERS)
    return redirect("reportes")

@csrf_exempt
def editar_reporte(request, id):
    if request.method == "POST":
        actualizado = {
            "descripcion": request.POST.get("descripcion"),
            "fecha": request.POST.get("fecha"),
            "docente": request.POST.get("docente")
        }
        requests.put(f"{API_URL}/reportes/{id}", json=actualizado, headers=API_HEADERS)
    return redirect("reportes")

def eliminar_reporte(request, id):
    requests.delete(f"{API_URL}/reportes/{id}", headers=API_HEADERS)
    return redirect("reportes")