from django.contrib import admin
from .models import Servicio, Avion, OrdenTrabajo


@admin.register(Avion)
class AvionAdmin(admin.ModelAdmin):
    list_display = ("matricula", "modelo", "propietario", "en_vuelo")
    list_filter = ("en_vuelo", "modelo")
    search_fields = ("matricula", "propietario__username")


@admin.register(OrdenTrabajo)
class OrdenAdmin(admin.ModelAdmin):
    # He quitado la columna que daba error. Ahora solo muestra lo básico.
    list_display = ("avion", "fecha_programada", "completado")
    list_filter = ("completado", "fecha_programada")
    filter_horizontal = (
        "servicios",
    )  # Esto hace que seleccionar servicios sea más bonito


admin.site.register(Servicio)
