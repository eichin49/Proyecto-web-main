from django import forms
from .models import Usuario, Direccion, Departamento, TipoIncidencia, Encuesta, Solicitud

# Formulario para crear y editar usuarios
class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'perfil', 'is_active']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'perfil': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

# Formulario para crear y editar direcciones
class DireccionForm(forms.ModelForm):
    class Meta:
        model = Direccion
        fields = ['nombre_direccion', 'nombre_encargado', 'correo_encargado', 'is_active']
        widgets = {
            'nombre_direccion': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre_encargado': forms.TextInput(attrs={'class': 'form-control'}),
            'correo_encargado': forms.EmailInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

# Formulario para crear y editar departamentos
class DepartamentoForm(forms.ModelForm):
    class Meta:
        model = Departamento
        fields = ['nombre_departamento', 'nombre_encargado', 'correo_encargado', 'direccion', 'is_active']
        widgets = {
            'nombre_departamento': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre_encargado': forms.TextInput(attrs={'class': 'form-control'}),
            'correo_encargado': forms.EmailInput(attrs={'class': 'form-control'}),
            'direccion': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

# Formulario para crear y editar tipos de incidencia
class TipoIncidenciaForm(forms.ModelForm):
    class Meta:
        model = TipoIncidencia
        fields = ['nombre_incidencia', 'direccion_incidencia', 'departamento_incidencia', 'is_active']
        widgets = {
            'nombre_incidencia': forms.TextInput(attrs={'class': 'form-control'}),
            'direccion_incidencia': forms.Select(attrs={'class': 'form-control'}),
            'departamento_incidencia': forms.Select(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

# Formulario para crear y editar plantillas de encuesta
class EncuestaForm(forms.ModelForm):
    class Meta:
        model = Encuesta
        fields = ['titulo', 'prioridad', 'tipo_incidencia', 'estado']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'prioridad': forms.Select(attrs={'class': 'form-control'}),
            'tipo_incidencia': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'})
        }

# Formulario para crear una Solicitud
class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        # ¡CORRECCIÓN AQUÍ! Los campos deben coincidir con los del modelo:
        fields = [
            'descripcion_incidente', # Corregido de 'descripcion'
            'ubicacion',             # Corregido de 'ubicacion_latitud' y 'ubicacion_longitud'
            'nombre_vecino', 
            'celular_vecino',        # Corregido de 'telefono_vecino'
            'email_vecino'           # Corregido de 'correo_vecino'
        ]
        widgets = {
            'descripcion_incidente': forms.Textarea(attrs={'class': 'form-control'}), # Corregido
            # 'ubicacion' en el modelo es un CharField simple, no lat/long
            'ubicacion': forms.TextInput(attrs={'class': 'form-control'}),          # Corregido
            'nombre_vecino': forms.TextInput(attrs={'class': 'form-control'}),
            'celular_vecino': forms.TextInput(attrs={'class': 'form-control'}),     # Corregido
            'email_vecino': forms.EmailInput(attrs={'class': 'form-control'}),      # Corregido
        }
