from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContenedorForm
from .models import Contenedor


def lista(request):
    contenedores = Contenedor.objects.all().order_by('nombre')
    return render(request, 'almacenamiento/lista.html', {
        'contenedores': contenedores,
    })


def crear(request):
    if request.method == 'POST':
        form = ContenedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('almacenamiento_lista')
    else:
        form = ContenedorForm()

    return render(request, 'almacenamiento/formulario.html', {'form': form})


def editar(request, pk):
    contenedor = get_object_or_404(Contenedor, pk=pk)

    if request.method == 'POST':
        form = ContenedorForm(request.POST, instance=contenedor)
        if form.is_valid():
            form.save()
            return redirect('almacenamiento_lista')
    else:
        form = ContenedorForm(instance=contenedor)

    return render(request, 'almacenamiento/formulario.html', {
        'form': form,
        'contenedor': contenedor,
    })


def eliminar(request, pk):
    contenedor = get_object_or_404(Contenedor, pk=pk)

    if request.method == 'POST':
        contenedor.delete()
        return redirect('almacenamiento_lista')

    return render(request, 'almacenamiento/confirmar_eliminar.html', {
        'contenedor': contenedor,
    })
