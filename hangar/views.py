from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Avion
from .forms import AvionForm
from django.contrib.auth import login
from .forms import AvionForm, RegistroUsuarioForm


@login_required
def lista_aviones(request):
    aviones = Avion.objects.filter(propietario=request.user)
    return render(request, "hangar/lista_aviones.html", {"aviones": aviones})


@login_required
def crear_avion(request):
    if request.method == "POST":
        form = AvionForm(request.POST)
        if form.is_valid():
            avion = form.save(commit=False)
            avion.propietario = request.user
            avion.save()
            return redirect("lista_aviones")
    else:
        form = AvionForm()
    return render(
        request, "hangar/form_avion.html", {"form": form, "titulo": "Registrar Avión"}
    )


@login_required
def editar_avion(request, id):
    avion = get_object_or_404(Avion, id=id, propietario=request.user)
    if request.method == "POST":
        form = AvionForm(request.POST, instance=avion)
        if form.is_valid():
            form.save()
            return redirect("lista_aviones")
    else:
        form = AvionForm(instance=avion)
    return render(
        request, "hangar/form_avion.html", {"form": form, "titulo": "Editar Avión"}
    )


@login_required
def eliminar_avion(request, id):
    avion = get_object_or_404(Avion, id=id, propietario=request.user)
    if request.method == "POST":
        avion.delete()
        return redirect("lista_aviones")
    return render(request, "hangar/confirmar_eliminar.html", {"avion": avion})


from .models import OrdenTrabajo


@login_required
def lista_mantenimientos(request):
    # Filtramos las órdenes que pertenecen a los aviones del usuario actual
    ordenes = OrdenTrabajo.objects.filter(avion__propietario=request.user).order_by(
        "-fecha_programada"
    )
    return render(request, "hangar/mantenimientos.html", {"ordenes": ordenes})


@login_required
def dashboard(request):
    aviones = Avion.objects.filter(propietario=request.user)
    total_aviones = aviones.count()
    aviones_en_vuelo = aviones.filter(en_vuelo=True).count()
    # Muestra los últimos 3 mantenimientos
    ultimos_servicios = OrdenTrabajo.objects.filter(
        avion__propietario=request.user
    ).order_by("-fecha_programada")[:3]

    context = {
        "total": total_aviones,
        "vuelo": aviones_en_vuelo,
        "servicios": ultimos_servicios,
    }
    return render(request, "hangar/dashboard.html", context)


def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("lista_aviones")
    else:
        form = RegistroUsuarioForm()
    return render(request, "registration/registro.html", {"form": form})
