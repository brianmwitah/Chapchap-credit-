from django.contrib import admin
from django.urls import path
from ChapChapapp import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('show/', views.show, name='show'),
    path('delete/<int:application_id>/', views.delete_application, name='delete_application'),
    path('edit/<int:application_id>/', views.edit_application, name='edit_application'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
