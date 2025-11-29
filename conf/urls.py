from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# Schema (OpenAPI) and Swagger UI views via drf-spectacular
schema_view = SpectacularSwaggerView.as_view(url_name='schema')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('', schema_view)
]



