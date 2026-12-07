from django.urls import path

from . import views

urlpatterns = [
    path('', views.lista, name='almacenamiento_lista'),
    path('crear/', views.crear, name='almacenamiento_crear'),
    path('<int:pk>/editar/', views.editar, name='almacenamiento_editar'),
    path('<int:pk>/eliminar/', views.eliminar, name='almacenamiento_eliminar'),
]
