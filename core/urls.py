"""
URL configuration for core project.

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
from django.urls import path, include
from django.views.i18n import set_language
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/login/', RedirectView.as_view(pattern_name='login', query_string=True), name='account_login'),
    path('accounts/signup/', RedirectView.as_view(pattern_name='login', query_string=True), name='account_signup'),
    path('accounts/', include('allauth.urls')),
    path('i18n/setlang/', set_language, name='set_language'),
    path('uz/', RedirectView.as_view(url='/', permanent=False)),
    path('uz/<path:extra>/', RedirectView.as_view(url='/%(extra)s', permanent=False)),
    path('', include('accounts.urls')),
    path('posts/', include('posts.urls')),
]
