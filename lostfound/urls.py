
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django_cas_ng import views as cas_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # CAS / SSO UI
    path(
        'accounts/login/',
        cas_views.LoginView.as_view(),
        name='cas_ng_login'
    ),
    path(
        'accounts/logout/',
        cas_views.LogoutView.as_view(),
        name='cas_ng_logout'
    ),

    # Local Django login fallback
    path(
        'accounts/local-login/',
        auth_views.LoginView.as_view(template_name='items/login.html'),
        name='login'
    ),

    path('', include('items.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
