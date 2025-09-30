import json
from django.views.generic import ListView, CreateView, TemplateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ValidationError
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.http import HttpResponseRedirect
from .models import Usuario, Direccion, Departamento, TipoIncidencia, Encuesta, Solicitud, CampoRespuesta
from .forms import UsuarioForm, DireccionForm, DepartamentoForm, TipoIncidenciaForm, EncuestaForm, SolicitudForm

# Vistas para la gestión de Usuarios
class UsuarioListView(ListView):
    model = Usuario
    template_name = 'municipalidad/usuario_list.html'
    context_object_name = 'usuarios'

class UsuarioCreateView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'municipalidad/usuario_form.html'
    success_url = reverse_lazy('usuario_list')

# Vistas para la gestión de Direcciones
class DireccionListView(ListView):
    model = Direccion
    template_name = 'municipalidad/direccion_list.html'
    context_object_name = 'direcciones'

class DireccionCreateView(CreateView):
    model = Direccion
    form_class = DireccionForm
    template_name = 'municipalidad/direccion_form.html'
    success_url = reverse_lazy('direccion_list')

# Vistas para la gestión de Departamentos
class DepartamentoListView(ListView):
    model = Departamento
    template_name = 'municipalidad/departamento_list.html'
    context_object_name = 'departamentos'

class DepartamentoCreateView(CreateView):
    model = Departamento
    form_class = DepartamentoForm
    template_name = 'municipalidad/departamento_form.html'
    success_url = reverse_lazy('departamento_list')

# Vistas para la gestión de Tipos de Incidencia
class TipoIncidenciaListView(ListView):
    model = TipoIncidencia
    template_name = 'municipalidad/tipoincidencia_list.html'
    context_object_name = 'tipos_incidencia'

class TipoIncidenciaCreateView(CreateView):
    model = TipoIncidencia
    form_class = TipoIncidenciaForm
    template_name = 'municipalidad/tipoincidencia_form.html'
    success_url = reverse_lazy('tipo_incidencia_create') # Corregido

# Vistas para la gestión de Encuestas (SECPLA)
class EncuestaListView(ListView):
    model = Encuesta
    template_name = 'municipalidad/encuesta_list.html'
    context_object_name = 'encuestas'

class EncuestaCreateView(CreateView):
    model = Encuesta
    form_class = EncuestaForm
    template_name = 'municipalidad/encuesta_form.html'
    success_url = reverse_lazy('encuesta_list')

    def form_invalid(self, form):
        print("Errores del formulario:", form.errors)
        return super().form_invalid(form)
    
# Vistas para el perfil Territorial
class SecplaDashboardView(TemplateView):
    template_name = 'municipalidad/secpla_dashboard.html'
    
class TerritorialDashboardView(TemplateView):
    template_name = 'municipalidad/territorial_dashboard.html'

class EncuestaTerritorialListView(ListView):
    model = Encuesta
    template_name = 'municipalidad/encuesta_territorial_list.html'
    context_object_name = 'encuestas'

class SolicitudCreateView(CreateView):
    model = Solicitud
    form_class = SolicitudForm
    template_name = 'municipalidad/solicitud_form.html'
    
    def get_success_url(self):
        return reverse_lazy('solicitud_list')

    def get_context_data(self, **kwargs):
        # Obtener la plantilla de encuesta seleccionada
        context = super().get_context_data(**kwargs)
        encuesta_id = self.kwargs.get('pk')
        encuesta = Encuesta.objects.get(pk=encuesta_id)
        context['encuesta'] = encuesta
        return context

    def form_valid(self, form):
        # Obtener el ID de la encuesta desde los argumentos de la URL
        encuesta_id = self.kwargs.get('pk')
        encuesta = Encuesta.objects.get(pk=encuesta_id)
        
        # Guardar la Solicitud, enlazándola con la plantilla de encuesta
        solicitud = form.save(commit=False)
        solicitud.plantilla_encuesta = encuesta
        # Asignar el usuario creador (asumimos un usuario autenticado por ahora)
        solicitud.creada_por_id = 1 # ID de un usuario Territorial, placeholder por ahora
        solicitud.save()

        # Procesar los campos dinámicos
        for key, value in self.request.POST.items():
            if key.startswith('campo_dinamico_'):
                campo_nombre = self.request.POST.get(f'label_{key}')
                CampoRespuesta.objects.create(
                    solicitud=solicitud,
                    nombre_campo=campo_nombre,
                    valor=value
                )

        return HttpResponseRedirect(self.get_success_url())

class SolicitudListView(ListView):
    model = Solicitud
    template_name = 'municipalidad/solicitud_list.html'
    context_object_name = 'solicitudes'

# Vista de detalle para una Solicitud
class SolicitudDetailView(DetailView):
    model = Solicitud
    template_name = 'municipalidad/solicitud_detalle.html'
    context_object_name = 'solicitud'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Obtener los campos dinámicos relacionados con la solicitud
        context['campos_respuestas'] = CampoRespuesta.objects.filter(solicitud=self.object)
        return context
