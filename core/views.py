from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout

def landing(request):
    """
    Vista pública para la página de bienvenida (Landing Page).
    Si el usuario ya está autenticado, lo redirige al dashboard.
    """
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'landing.html')

@login_required
def dashboard(request):
    """
    Vista protegida (requiere autenticación) para mostrar el contenido académico
    de Inteligencia Artificial y Redes Neuronales Artificiales.
    """
    return render(request, 'dashboard.html')

def logout_view(request):
    """
    Vista personalizada para cerrar la sesión del usuario
    y redirigirlo a la landing page.
    """
    auth_logout(request)
    return redirect('landing')

