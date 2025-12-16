from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import EmployerRegistrationForm, VacancyForm
from .models import User, Empleador, Trabajador, Vacante, Contratacion, Pago
import uuid

# Vista principal que redirige a los usuarios a su dashboard según su rol.
def home(request):
    if request.user.is_authenticated:
        if request.user.user_type == 'EMPLEADOR':
            return redirect('employer_dashboard')
        elif request.user.user_type == 'TRABAJADOR':
            return redirect('worker_profile')
    return redirect('login')

# Vista para el registro de nuevos empleadores.
def employer_register(request):
    if request.method == 'POST':
        form = EmployerRegistrationForm(request.POST)
        if form.is_valid():
            # Crea un nuevo usuario pero no lo guarda todavía.
            user = form.save(commit=False)
            # Establece la contraseña y el tipo de usuario.
            user.set_password(form.cleaned_data['password'])
            user.user_type = 'EMPLEADOR'
            user.save()
            # Crea el perfil de empleador asociado.
            Empleador.objects.create(user=user)
            return redirect('login')
    else:
        form = EmployerRegistrationForm()
    return render(request, 'employer/register.html', {'form': form})

# Vista para el panel de control del empleador.
@login_required
def employer_dashboard(request):
    # Obtiene el empleador y sus vacantes activas.
    empleador = get_object_or_404(Empleador, user=request.user)
    vacantes = Vacante.objects.filter(empleador=empleador, activa=True)
    # Obtiene todos los trabajadores verificados.
    trabajadores = Trabajador.objects.filter(estado='VERIFICADO')
    return render(request, 'employer/dashboard.html', {'vacantes': vacantes, 'trabajadores': trabajadores})

# Vista para crear una nueva vacante.
@login_required
def create_vacancy(request):
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            # Crea la vacante y la asocia con el empleador actual.
            vacante = form.save(commit=False)
            vacante.empleador = request.user.empleador
            vacante.save()
            return redirect('employer_dashboard')
    else:
        form = VacancyForm()
    return render(request, 'employer/create_vacancy.html', {'form': form})

# Vista para contratar a un trabajador para una vacante específica.
@login_required
def hire_worker(request, trabajador_id):
    # Obtiene el trabajador y la vacante de forma segura.
    trabajador = get_object_or_404(Trabajador, pk=trabajador_id)
    vacante_id = request.POST.get('vacante_id')
    vacante = get_object_or_404(Vacante, pk=vacante_id, empleador=request.user.empleador)

    # Calcula la comisión y el monto a pagar.
    comision = vacante.salario * 0.10
    monto_a_pagar = vacante.salario - comision
    id_transaccion = str(uuid.uuid4())

    # Crea el registro de la contratación.
    Contratacion.objects.create(
        vacante=vacante,
        trabajador=trabajador,
        comision=comision,
        monto_a_pagar=monto_a_pagar,
        id_transaccion=id_transaccion
    )

    # Desactiva la vacante.
    vacante.activa = False
    vacante.save()

    return redirect('employer_dashboard')

# Vista para el perfil del trabajador.
@login_required
def worker_profile(request):
    # Obtiene el perfil del trabajador y su historial de pagos.
    trabajador = get_object_or_404(Trabajador, user=request.user)
    contrataciones = Contratacion.objects.filter(trabajador=trabajador)
    pagos = Pago.objects.filter(contratacion__in=contrataciones)
    return render(request, 'worker/profile.html', {'trabajador': trabajador, 'pagos': pagos})
