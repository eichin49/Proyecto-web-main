from django.urls import path
from .views import (
    UsuarioListView, UsuarioCreateView,
    DireccionListView, DireccionCreateView,
    DepartamentoListView, DepartamentoCreateView,
    TipoIncidenciaListView, TipoIncidenciaCreateView,
    EncuestaListView, EncuestaCreateView,
    SecplaDashboardView,
    TerritorialDashboardView,
    EncuestaTerritorialListView,
    SolicitudCreateView,
    SolicitudListView,
    SolicitudDetailView, # Se importa la nueva vista
)

urlpatterns = [
    # URL para el panel de control SECPLA
    path('secpla/', SecplaDashboardView.as_view(), name='secpla_dashboard'),
    
    # URLs para la gestión de Usuarios
    path('usuarios/', UsuarioListView.as_view(), name='usuario_list'),
    path('usuarios/crear/', UsuarioCreateView.as_view(), name='usuario_create'),

    # URLs para la gestión de Direcciones
    path('direcciones/', DireccionListView.as_view(), name='direccion_list'),
    path('direcciones/crear/', DireccionCreateView.as_view(), name='direccion_create'),

    # URLs para la gestión de Departamentos
    path('departamentos/', DepartamentoListView.as_view(), name='departamento_list'),
    path('departamentos/crear/', DepartamentoCreateView.as_view(), name='departamento_create'),

    # URLs para la gestión de Tipos de Incidencia
    path('tipos_incidencia/', TipoIncidenciaListView.as_view(), name='tipo_incidencia_list'),
    path('tipos_incidencia/crear/', TipoIncidenciaCreateView.as_view(), name='tipo_incidencia_create'),

    # URLs para la gestión de Encuestas (SECPLA)
    path('encuestas/', EncuestaListView.as_view(), name='encuesta_list'),
    path('encuestas/crear/', EncuestaCreateView.as_view(), name='encuesta_create'),
    
    # --- URLs para el perfil Territorial ---
    path('', TerritorialDashboardView.as_view(), name='territorial_dashboard'),
    path('territorial/encuestas/', EncuestaTerritorialListView.as_view(), name='encuesta_territorial_list'),
    path('territorial/solicitudes/<int:pk>/crear/', SolicitudCreateView.as_view(), name='solicitud_create'),
    path('territorial/solicitudes/', SolicitudListView.as_view(), name='solicitud_list'),
    # Nueva URL para el detalle de la solicitud
    path('territorial/solicitudes/<int:pk>/', SolicitudDetailView.as_view(), name='solicitud_detalle'),
]
