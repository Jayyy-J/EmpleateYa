# MVP de Verificación de Identidad y Gestión de Pagos

## Objetivo

Construir un Producto Mínimo Viable (MVP) como una Aplicación Web que valide la propuesta de valor de la Verificación de Identidad Física y la Gestión de Pagos Simplificada en el mercado laboral colombiano. El MVP está diseñado para ser funcional en una única oficina piloto.

## Estructura Tecnológica (Stack)

*   **Frontend**: HTML5, CSS (con Bootstrap para un diseño ligero y adaptable), JavaScript.
*   **Backend**: Python/Django para un desarrollo rápido y escalable.
*   **Base de Datos**: SQLite (para simplicidad en el MVP).

## Roles y Módulos

El sistema define tres roles de usuario, cada uno con un módulo y funcionalidades específicas:

### 1. Operador de Oficina
*   **Acceso**: Portal de Administración de Django.
*   **Funcionalidades**:
    *   **Registro/Verificación**: Ingresar datos del trabajador (Cédula, foto, Categoría Laboral).
    *   **Cambio de Estado**: Marcar a un trabajador como "VERIFICADO" o "PENDIENTE".
    *   **Gestión de Pagos**: Registrar la entrega de efectivo y marcar los pagos como "ENTREGADO".

### 2. Empleador (Cliente Contratista)
*   **Acceso**: Portal Web para Empleadores.
*   **Funcionalidades**:
    *   **Publicación de Vacantes**: Formulario para registrar título, descripción, salario y ubicación.
    *   **Búsqueda y Visualización**: Panel para ver perfiles de trabajadores verificados.
    *   **Contratación**: Botón para "CONTRATAR" a un trabajador, iniciando el ciclo de comisión.

### 3. Trabajador
*   **Acceso**: Perfil de Consulta (Solo Vista).
*   **Funcionalidades**:
    *   **Perfil de Verificación**: Ver su propio perfil y estado de verificación.
    *   **Historial de Pagos**: Consultar la lista de pagos recibidos.

## Flujo Crítico de la Aplicación

1.  Un **trabajador** acude a la oficina piloto.
2.  El **Operador** verifica su identidad, crea su perfil y lo marca como **VERIFICADO**.
3.  Un **Empleador** se registra en el portal web y publica una vacante.
4.  El **Empleador** selecciona a un trabajador verificado y hace clic en "CONTRATAR".
5.  El sistema genera un ID de transacción y calcula la comisión y el monto a pagar.
6.  El **Empleador** realiza el pago manualmente (fuera de la aplicación).
7.  El **Operador** registra la entrega del efectivo al trabajador, completando el ciclo.

## Instrucciones para Ejecutar el Proyecto

Sigue estos pasos para configurar y ejecutar el proyecto en tu entorno local:

### 1. Clonar el Repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd <NOMBRE_DEL_DIRECTORIO>
```

### 2. Crear un Entorno Virtual

Es recomendable crear un entorno virtual para aislar las dependencias del proyecto.

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar las Dependencias

Instala todas las librerías necesarias que se encuentran en el archivo `requirements.txt`.

```bash
pip install -r requirements.txt
```

### 4. Aplicar las Migraciones

Aplica las migraciones para configurar el esquema de la base de datos.

```bash
python manage.py migrate
```

### 5. Crear un Superusuario

Crea un superusuario para acceder al Portal de Administración de Django (rol de Operador).

```bash
python manage.py createsuperuser
```

Sigue las instrucciones para establecer un nombre de usuario, correo electrónico y contraseña.

### 6. Ejecutar el Servidor de Desarrollo

Inicia el servidor de desarrollo de Django.

```bash
python manage.py runserver
```

La aplicación estará disponible en `http://127.0.0.1:8000`.

### 7. Acceder a los Portales

*   **Portal del Operador**: Accede a `http://127.0.0.1:8000/admin` y utiliza las credenciales del superusuario.
*   **Portal del Empleador**: Regístrate en `http://127.0.0.1:8000/register`.
*   **Perfil del Trabajador**: El Operador puede crear usuarios de tipo "Trabajador" desde el admin.
```
