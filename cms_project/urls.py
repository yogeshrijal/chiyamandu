
from django.contrib import admin
from django.urls import path, include
admin.site.site_header = "Cafe Management System"
admin.site.site_title = "Cafe Admin Portal"
admin.site.index_title = "Dashboard"


urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/", include("authentication.urls")),
    path("", include("cms_app.urls")),
    path("manager/", include("cms_manager_app.urls")),
]
