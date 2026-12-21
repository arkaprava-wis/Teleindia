from django.contrib.sitemaps import Sitemap

from .models import Blog, DataCenter, Service


class BlogSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.8

    def items(self):
        return Blog.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at  # Ensure you have `updated_at` in your model


class DataCenterSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.8

    def items(self):
        return DataCenter.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at  # Ensure you have `updated_at` in your model


class ServiceSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.8

    def items(self):
        return Service.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated_at  # Ensure you have `updated_at` in your model
