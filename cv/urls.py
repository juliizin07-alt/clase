from django.contrib import admin
from django.urls import path
from cv_app.views import home

urlpatterns = [
    path('admin/', admin.site.path),
    path('', home, name='home'), # Esto hace que tu CV sea la página principal
]