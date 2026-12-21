"""
URL configuration for conf project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
"""
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap

from apps.smart_header.sitemaps import *
from .views import CustomView404, CustomView500, DashboardView


sitemaps = {
    'blog': BlogSitemap,
    'data_center': DataCenterSitemap,
    'service': ServiceSitemap,
}


urlpatterns = [
    path('sitemap.xml/', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt/', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),

    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('backend/', include('apps.backend.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('', include('apps.frontend.urls')),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


# Custome 403,404,500 Errors Handling
# handler403 = CustomView403.as_view()
handler404 = CustomView404.as_view()
handler500 = CustomView500.as_view()