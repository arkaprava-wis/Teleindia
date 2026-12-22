import json
from apps.smart_header.models import *
from django.conf import settings

def smart_config(request):
    context = {}

    # Exclude processing for URLs starting with "/backend"
    if request.path.startswith("/backend/") or request.path == '/dashboard/':
        return context
    
    meta_data_path = f'{settings.MEDIA_ROOT}/seo/meta_data.json'
    with open(meta_data_path, "r", encoding="utf-8") as file:
        meta_data = json.load(file)
    
    # FOR SEO
    meta_data = meta_data.get(request.path, None)
    context['meta_data'] = meta_data

    context['contact_us'] = ContactUs.objects.filter(is_active=True, is_footer=True).first()
    context['top_headers'] = TopHeader.objects.filter(is_active=True)
    context['headers'] = Header.objects.filter(is_active=True, parent=None)
    context['footers'] = Footer.objects.filter(is_active=True, parent=None)
    context['footer_offices'] = FooterOfficeLocation.objects.filter(is_active=True).order_by('order', 'id')
    context['certificates'] = Certificate.objects.filter(is_active=True)
    context['partners'] = Partner.objects.filter(is_active=True)
    context['testimonials'] = Testimonial.objects.filter(is_active=True)
    context['why_datasamudras'] = WhyDatasamudra.objects.filter(is_active=True)
    context['call_to_action'] = CallToAction.objects.filter(is_active=True).order_by('?').first()
    context['chat_with_us'] = ChatWithUs.objects.filter(is_active=True).first()

    context['section_client_say'] = SectionClientSay.objects.filter(is_active=True).first()
    context['section_partner_experience'] = SectionPartnerExperience.objects.filter(is_active=True).first()
    context['section_our_certificate'] = SectionOurCertificate.objects.filter(is_active=True).first()
    context['section_why_datasamudra'] = SectionWhyDatasamudra.objects.filter(is_active=True).first()
    context['about_datasamudra'] = AboutDatasamudra.objects.filter(is_active=True).first()

    return context
