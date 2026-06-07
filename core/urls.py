from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", include("apps.dashboard.urls")),
    path("api/alerts/", include("apps.alert.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("api/", include("apps.vessels.urls")),
    path("admin/", admin.site.urls),
    path("playground/", include("apps.playground.urls")),
    path(
        "route-generator/",
        include("apps.route_generator.urls"),
    ),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
