
from django.contrib import admin
from django.urls import path,include

from django.urls import path
from drf_spectacular.views import (SpectacularAPIView,SpectacularRedocView,SpectacularSwaggerView)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/contact/', include('contact.urls')),
    path('api/properties/', include('properties.urls')),
    path('api/events/', include('events.urls')),
    path('api/boards/', include('Board.urls')),
    path('api/teams/', include('Team.urls')),
    path('api/accounts/', include('AccountAuth.urls')),
        # Raw OpenAPI 3 schema (JSON/YAML)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # Interactive Swagger UI
    path("api/docs/",SpectacularSwaggerView.as_view(url_name="schema"),name="swagger-ui",),
    # ReDoc UI
    path("api/redoc/",SpectacularRedocView.as_view(url_name="schema"),name="redoc",),
]
