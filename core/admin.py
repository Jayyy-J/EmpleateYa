from django.contrib import admin
from .models import User, Trabajador, Empleador, Operador, Vacante, Contratacion, Pago

admin.site.register(User)
admin.site.register(Trabajador)
admin.site.register(Empleador)
admin.site.register(Operador)
admin.site.register(Vacante)
admin.site.register(Contratacion)
admin.site.register(Pago)
