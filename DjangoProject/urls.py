"""
URL configuration for DjangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('xxx/xxx',views.home),
    path('admin/', admin.site.urls),
    path('login/',views.login),
    path('logout/', views.logout),

    path('depart/list/',views.depart_list),
    path('depart/add/',views.depart_add),
    path('depart/delete/',views.depart_delete),
    path('depart/edit/',views.depart_edit),

    path('asset/list/',views.asset_list),
    path('asset/add/',views.asset_add),
    path('asset/edit/',views.asset_edit),
    path('asset/<int:aid>/delete/',views.asset_delete),

    path('user/list/',views.user_list),
    path('user/add/',views.user_add),
    path('user/<int:uid>/edit/',views.user_edit),
    path('user/<int:uid>/delete/',views.user_delete),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
