from django.contrib import admin
from django.urls import include, path, re_path
from django.http import HttpResponse

def favicon(request):
    return HttpResponse(status=204)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),

    # handle favicon with and without trailing slash
    path("favicon.ico", favicon),
    path("favicon.ico/", favicon),
    re_path(r"^favicon\.ico/?$", favicon),

    path("", include("ChatRoomApp.urls")),
]
