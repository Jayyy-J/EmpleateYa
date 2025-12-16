from django.db import models
from django.contrib.auth.models import AbstractUser

# Define el modelo de usuario personalizado, extendiendo el AbstractUser de Django.
class User(AbstractUser):
    # Opciones para el tipo de usuario, permitiendo la asignación de roles.
    USER_TYPE_CHOICES = (
      ("OPERADOR", "Operador de Oficina"),
      ("EMPLEADOR", "Empleador"),
      ("TRABAJADOR", "Trabajador"),
    )
    # Campo para almacenar el tipo de usuario, con un valor por defecto.
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default="TRABAJADOR")

# Modelo para los datos del trabajador.
class Trabajador(models.Model):
    # Opciones para el estado de verificación del trabajador.
    ESTADO_CHOICES = (
        ("PENDIENTE", "Pendiente"),
        ("VERIFICADO", "Verificado"),
    )
    # Relación uno a uno con el modelo User para vincular el perfil del trabajador.
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    # Cédula de identidad del trabajador.
    cedula = models.CharField(max_length=20, unique=True)
    # Foto del trabajador, que se subirá a un directorio específico.
    foto = models.ImageField(upload_to='fotos_trabajadores/')
    # Categoría laboral para clasificar el tipo de trabajo.
    categoria_laboral = models.CharField(max_length=100)
    # Estado de verificación del perfil del trabajador.
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default="PENDIENTE")

    def __str__(self):
        return self.user.username

# Modelo para el empleador.
class Empleador(models.Model):
    # Relación uno a uno con el modelo User.
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)

    def __str__(self):
        return self.user.username

# Modelo para el operador de oficina.
class Operador(models.Model):
    # Relación uno a uno con el modelo User.
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)

    def __str__(self):
        return self.user.username

# Modelo para las vacantes de trabajo.
class Vacante(models.Model):
    # Relación con el empleador que publica la vacante.
    empleador = models.ForeignKey(Empleador, on_delete=models.CASCADE)
    # Título del puesto de trabajo.
    titulo = models.CharField(max_length=200)
    # Descripción detallada de la vacante.
    descripcion = models.TextField()
    # Salario ofrecido para el puesto.
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    # Ubicación del puesto de trabajo.
    ubicacion = models.CharField(max_length=200)
    # Estado de la vacante, para saber si sigue disponible.
    activa = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo

# Modelo para gestionar la contratación de un trabajador.
class Contratacion(models.Model):
    # Relación con la vacante que se ha cubierto.
    vacante = models.ForeignKey(Vacante, on_delete=models.CASCADE)
    # Relación con el trabajador que ha sido contratado.
    trabajador = models.ForeignKey(Trabajador, on_delete=models.CASCADE)
    # Fecha y hora en que se realizó la contratación.
    fecha_contratacion = models.DateTimeField(auto_now_add=True)
    # Comisión generada por la contratación.
    comision = models.DecimalField(max_digits=10, decimal_places=2)
    # Monto a pagar al trabajador después de la comisión.
    monto_a_pagar = models.DecimalField(max_digits=10, decimal_places=2)
    # Identificador único para la transacción.
    id_transaccion = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.trabajador} contratado para {self.vacante}"

# Modelo para registrar los pagos.
class Pago(models.Model):
    # Opciones para el estado del pago.
    ESTADO_CHOICES = (
        ("PENDIENTE", "Pendiente"),
        ("ENTREGADO", "Entregado"),
    )
    # Relación con la contratación que genera el pago.
    contratacion = models.ForeignKey(Contratacion, on_delete=models.CASCADE)
    # Relación con el operador que registra el pago.
    operador = models.ForeignKey(Operador, on_delete=models.CASCADE)
    # Fecha y hora en que se realizó el pago.
    fecha_pago = models.DateTimeField(auto_now_add=True)
    # Estado del pago, para saber si ha sido entregado.
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default="PENDIENTE")

    def __str__(self):
        return f"Pago para {self.contratacion}"
