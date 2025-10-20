from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    #DOCENTES
    path("docentes/", views.docentes, name="docentes"),
    path("docentes/agregar/", views.agregar_docente, name="agregar_docente"),
    path("docentes/editar/<str:id>/", views.editar_docente, name="editar_docente"),
    path("docentes/eliminar/<str:id>/", views.eliminar_docente, name="eliminar_docente"),
    #ESTUDIANTES
    path("estudiantes/", views.estudiantes, name="estudiantes"),
    path("estudiantes/agregar/", views.agregar_estudiante, name="agregar_estudiante"),
    path("estudiantes/editar/<str:id>/", views.editar_estudiante, name="editar_estudiante"),
    path("estudiantes/eliminar/<str:id>/", views.eliminar_estudiante, name="eliminar_estudiante"),
    #SALAS
    path("salas/", views.salas, name="salas"),
    path("salas/agregar/", views.agregar_sala, name="agregar_sala"),
    path("salas/editar/<str:id>/", views.editar_sala, name="editar_sala"),
    path("salas/eliminar/<str:id>/", views.eliminar_sala, name="eliminar_sala"),
    #MATERIALES
    path("materiales/", views.materiales, name="materiales"),
    path("materiales/agregar/", views.agregar_material, name="agregar_material"),
    path("materiales/editar/<str:id>/", views.editar_material, name="editar_material"),
    path("materiales/eliminar/<str:id>/", views.eliminar_material, name="eliminar_material"),
    #PRESTAMOS
    path("prestamos/", views.prestamos, name="prestamos"),
    path("prestamos/agregar/", views.agregar_prestamo, name="agregar_prestamo"),
    path("prestamos/editar/<str:id>/", views.editar_prestamo, name="editar_prestamo"),
    path("prestamos/eliminar/<str:id>/", views.eliminar_prestamo, name="eliminar_prestamo"),
    #REPORTES
    path("reportes/", views.reportes, name="reportes"),
    path("reportes/agregar/", views.agregar_reporte, name="agregar_reporte"),
    path("reportes/editar/<str:id>/", views.editar_reporte, name="editar_reporte"),
    path("reportes/eliminar/<str:id>/", views.eliminar_reporte, name="eliminar_reporte"),
]