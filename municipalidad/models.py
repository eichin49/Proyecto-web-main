from django.db import models

# Se agrega el modelo Usuario
class Usuario(models.Model):
    # Atributos de Usuario
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    # Atributo para el perfil, se usan opciones para mayor control
    PERFILES_CHOICES = (
        ('Administrador', 'Usuario Administrador'),
        ('Direccion', 'Usuario Dirección'),
        ('Departamento', 'Usuario Departamento'),
        ('Territorial', 'Usuario Territorial'),
        ('Cuadrilla', 'Usuario Cuadrilla'),
    )
    perfil = models.CharField(max_length=20, choices=PERFILES_CHOICES)
    # Para la funcionalidad de Activar/Bloquear
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.nombre} {self.apellido} - {self.perfil}'

# Se agrega el modelo Direccion
class Direccion(models.Model):
    # Atributos de Direccion
    nombre_direccion = models.CharField(max_length=255)
    nombre_encargado = models.CharField(max_length=100)
    correo_encargado = models.EmailField()
    # Para la funcionalidad de Activar/Bloquear
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_direccion

# Se agrega el modelo Departamento
class Departamento(models.Model):
    # Atributos de Departamento
    nombre_departamento = models.CharField(max_length=255)
    nombre_encargado = models.CharField(max_length=100)
    correo_encargado = models.EmailField()
    # Se establece la relación 1:N con la entidad Dirección
    direccion = models.ForeignKey(Direccion, on_delete=models.CASCADE)
    # Para la funcionalidad de Activar/Bloquear
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_departamento

# Se agrega el modelo TipoIncidencia
class TipoIncidencia(models.Model):
    # Atributos de TipoIncidencia
    nombre_incidencia = models.CharField(max_length=255)
    # Se establece la relación 1:N con la entidad Dirección
    direccion_incidencia = models.ForeignKey(Direccion, on_delete=models.CASCADE)
    # Se establece la relación 1:N con la entidad Departamento
    departamento_incidencia = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    # Para la funcionalidad de Activar/Bloquear
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_incidencia

# Se agrega el modelo Encuesta (Plantilla)
class Encuesta(models.Model):
    # Atributos de Encuesta
    titulo = models.CharField(max_length=255)
    # Este campo almacenará la estructura de los campos de la encuesta en formato JSON
    campos = models.JSONField(blank=True, null=True)
    # Atributos de la encuesta
    prioridad = models.CharField(max_length=10, choices=[('alta', 'Alta'), ('normal', 'Normal'), ('baja', 'Baja')])
    # Se establece la relación 1:N con TipoIncidencia
    tipo_incidencia = models.ForeignKey(TipoIncidencia, on_delete=models.CASCADE)
    # Para la funcionalidad de Activar/Bloquear y el estado de la encuesta
    ESTADOS_CHOICES = (
        ('creado', 'Creado'),
        ('vigente', 'Vigente'),
        ('bloqueado', 'Bloqueado'),
        ('fin', 'Finalizado'),
    )
    estado = models.CharField(max_length=20, choices=ESTADOS_CHOICES, default='creado')
    
    def __str__(self):
        return self.titulo

# Se agrega el modelo Solicitud (lo que llamaste Encuesta_Creada en tu modelo)
class Solicitud(models.Model):
    # Relación 1:1 con la plantilla de encuesta
    plantilla_encuesta = models.ForeignKey(Encuesta, on_delete=models.CASCADE)
    # Atributos de la solicitud
    descripcion_incidente = models.TextField()
    ubicacion = models.CharField(max_length=255)
    # Para almacenar los datos del vecino
    nombre_vecino = models.CharField(max_length=100)
    celular_vecino = models.CharField(max_length=20)
    email_vecino = models.EmailField()
    # Atributo para el estado de la solicitud
    ESTADOS_SOLICITUD_CHOICES = (
        ('recibida', 'Recibida'),
        ('derivada', 'Derivada'),
        ('rechazada', 'Rechazada'),
        ('aceptada', 'Aceptada'),
        ('asignada', 'Asignada'),
        ('en_proceso', 'En Proceso'),
        ('finalizada', 'Finalizada'),
    )
    estado = models.CharField(max_length=20, choices=ESTADOS_SOLICITUD_CHOICES, default='recibida')
    # Relación con el usuario que la crea (Territorial)
    creada_por = models.ForeignKey(Usuario, related_name='solicitudes_creadas', on_delete=models.CASCADE)
    # Relación con el usuario responsable (Cuadrilla)
    asignada_a = models.ForeignKey(Usuario, related_name='solicitudes_asignadas', null=True, blank=True, on_delete=models.SET_NULL)
    
    def __str__(self):
        return f'Solicitud de {self.nombre_vecino} - {self.estado}'

# Se agrega el modelo Evidencia (lo que llamaste Evidencia_Cuadrilla en tu modelo)
class Evidencia(models.Model):
    # Relación N:1 con Solicitud
    solicitud = models.ForeignKey(Solicitud, on_delete=models.CASCADE)
    # Atributos de evidencia
    imagen_url = models.URLField(blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    audio_url = models.URLField(blank=True, null=True)
    # Descripción para las evidencias
    descripcion = models.TextField(blank=True, null=True)
    # Quién sube la evidencia (Cuadrilla)
    subida_por = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    
    def __str__(self):
        return f'Evidencia para Solicitud #{self.solicitud.id}'

# Se agrega el modelo para manejar la relación N:M entre Departamento y Cuadrilla
# para que una cuadrilla pertenezca a un departamento
class Cuadrilla(models.Model):
    nombre_cuadrilla = models.CharField(max_length=100)
    miembros = models.ManyToManyField(Usuario)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre_cuadrilla

# Se agrega el modelo para almacenar los campos dinámicos de las encuestas creadas
class CampoRespuesta(models.Model):
    solicitud = models.ForeignKey(Solicitud, on_delete=models.CASCADE)
    nombre_campo = models.CharField(max_length=255)
    valor = models.TextField()

    def __str__(self):
        return f'Respuesta para {self.nombre_campo}'