from django.contrib import admin
from django.urls import path
from cv_app.views import home  # Esta línea es la que fallaba

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
]