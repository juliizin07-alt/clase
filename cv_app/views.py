from django.shortcuts import render

# Esta es la función que maneja la página de inicio
def home(request):
    return render(request, 'cv.html')