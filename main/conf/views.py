
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

from apps.smart_header.models import *
from apps.smart_header.forms import *



class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'backend/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Dashboard'

        context['our_teams_count'] = OurTeam.objects.count()
        context['job_applications_count'] = JobApplication.objects.count()
        context['jobs_count'] = Job.objects.count()
        context['enquiries_count'] = Enquiry.objects.count()
        context['offers_count'] = Offer.objects.count()
        context['blogs_count'] = Blog.objects.count()
        context['services_count'] = Service.objects.count()
        context['data_centers_count'] = DataCenter.objects.count()
        context['seo_meta_data'] = SeoMetaData.objects.first()
        return context


# For 403,404,500 Error
# class CustomView403(TemplateView):
#     template_name = 'errors/403.html'


class CustomView404(TemplateView):
    template_name = 'frontend/404.html'


class CustomView500(TemplateView):
    template_name = 'frontend/500.html'