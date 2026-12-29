from django.contrib import messages
from django.views.generic import TemplateView, CreateView, ListView, DetailView
from django.http import Http404
from django.utils.html import strip_tags
from django.utils.timezone import localtime, now

from apps.smart_header.models import *
from apps.smart_header.forms import *


class IndexView(TemplateView):
    template_name = 'frontend/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = ''
        
        context['data_center_services'] = DataCenterService.objects.filter(is_active=True)
        context['facilities'] = Facility.objects.filter(is_active=True)
        context['exclusive_offers'] = ExclusiveOffer.objects.filter(is_active=True)
        context['company_profiles'] = CompanyProfile.objects.filter(is_active=True)
        context['banners'] = Banner.objects.filter(is_active=True)
        context['blogs'] = Blog.objects.filter(is_active=True)[:3]

        context['about_us'] = AboutUs.objects.filter(is_active=True).first()
        context['section_blog'] = SectionBlog.objects.filter(is_active=True).first()
        context['section_facility'] = SectionDatasamudraFacility.objects.filter(is_active=True).first()
        context['section_exclusive_offer'] = SectionExclusiveOffer.objects.filter(is_active=True).first()
        context['section_company_profile'] = SectionCompanyProfile.objects.filter(is_active=True).first()
        context['section_data_center_service'] = SectionDataCenterService.objects.filter(is_active=True).first()
        context['offer'] = Offer.objects.filter(is_active=True, is_popup=True).order_by('?').first()

        return context
    

class FaqView(TemplateView):
    template_name = 'frontend/faq.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Faq'
        
        context['about_faq'] = AboutFaq.objects.filter(is_active=True).first()
        context['objects'] = Faq.objects.filter(is_active=True)
        return context

class OfferView(TemplateView):
    template_name = 'frontend/offer.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Offer Listing'
        
        context['about_offer'] = AboutOffer.objects.filter(is_active=True).first()
        context['offers'] = Offer.objects.filter(is_active=True)
        return context


class PrivacyPolicyView(TemplateView):
    template_name = 'frontend/privacy_and_policy.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Privacy and Policy'
        
        context['object'] = PrivacyPolicy.objects.filter(is_active=True).first()
        return context
    

class TermsAndConditionView(TemplateView):
    template_name = 'frontend/terms_and_conditions.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Terms and Conditions'
        
        context['object'] = TermsAndCondition.objects.filter(is_active=True).first()
        return context
    

class NewsView(TemplateView):
    template_name = 'frontend/news.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Brochures'
        
        context['about_brochure'] = AboutBrochure.objects.filter(is_active=True).first()
        context['objects'] = Brochure.objects.filter(is_active=True)
        return context


class AboutUsView(TemplateView):
    template_name = 'frontend/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'About Us'
        
        context['our_teams'] = OurTeam.objects.filter(is_active=True)
        context['about_us'] = AboutUs.objects.filter(is_active=True).first()
        context['about_us_contents'] = AboutUsContent.objects.filter(is_active=True)
        return context


class AboutGNOCView(TemplateView):
    template_name = 'frontend/gnoc.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'About GNOC'
        
        context['about_gnoc'] = AboutGNOC.objects.filter(is_active=True).first()
        context['gnoc_features'] = GNOCFeature.objects.filter(is_active=True)
        return context


class ContactUsView(CreateView):
    template_name = 'frontend/contact_us.html'
    model = Enquiry
    form_class = EnquiryForm
    success_url = reverse_lazy('contact_us')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Contact Us'

        context['about_contact_us'] = AboutContactUs.objects.filter(is_active=True).first()
        context['get_in_touch'] = ContactUs.objects.filter(is_active=True, is_footer=False).first()
        return context
    
    def form_valid(self, form):
        company_name = self.request.POST.get('company_name', None)
        contact_method = self.request.POST.get('contact_method', None)
        services = self.request.POST.getlist('services[]', [])
        website = self.request.POST.get('website', None)

        if website:
            msg = f"""
Website: { website if website else "N/A" }
Message:
{ form.instance.message }
"""
        if contact_method:
            msg = f"""
Contact Via: { contact_method }
Company Name: { company_name if company_name else "N/A" }
Interested Services: { ', '.join(services) if services else "N/A" }
"""        
        form.instance.message = msg
        response = super().form_valid(form)        
        messages.success(self.request, "Your enquiry has been submitted successfully!")
        return response

    def form_invalid(self, form):
        messages.error(self.request, "There was an error submitting your enquiry. Please check the form and try again.")
        return super().form_invalid(form)


class CareerView(CreateView):
    template_name = 'frontend/career.html'
    model = JobApplication
    form_class = JobApplicationForm
    success_url = reverse_lazy('career')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Career Details'
        
        context['about_career'] = AboutCareer.objects.filter(is_active=True).order_by('?').first()
        context['work_with_us'] = WorkWithUs.objects.filter(is_active=True)
        context['jobs'] = Job.objects.filter(is_active=True, is_closed=False)
        return context
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Your job application has been submitted successfully!")
        return response

    def form_invalid(self, form):
        print(form.errors)
        messages.error(self.request, "There was an error submitting your job application. Please check the form and try again.")
        return super().form_invalid(form)


class DataCenterDetailView(DetailView):
    template_name = "frontend/data_center.html"
    model = DataCenter
    slug_url_kwarg = 'slug'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f'Data Center - {self.get_object().name}'
        return context



class ServiceDetailView(DetailView):
    template_name = "frontend/services.html"
    model = Service
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f'Service - {self.get_object().name}'
        return context


class EventListView(ListView):
    template_name = "frontend/events/list.html"
    model = Event
    context_object_name = 'events'

    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Gallery'

        context['about_gallery'] = AboutGallery.objects.filter(is_active=True).first()
        return context
    

class EventCalendarView(TemplateView):
    template_name = 'frontend/events/calendar.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Events Calendar'

        events = Event.objects.filter(is_active=True).prefetch_related('images')
        calendar_events = []
        for event in events:
            gallery_image = event.images.first()
            image = event.featured_image or (gallery_image.image if gallery_image else None)
            summary = event.summary or strip_tags(event.description or '')
            calendar_events.append({
                'id': event.pk,
                'title': event.title,
                'start': localtime(event.date).date().isoformat(),
                'time_label': event.time_label,
                'event_type': event.event_type,
                'type_label': f'{event.get_event_type_display()} Event',
                'category': event.category,
                'badge': event.badge,
                'audience': event.audience,
                'is_featured': event.is_featured,
                'summary': summary,
                'description': strip_tags(event.description or ''),
                'location': event.location,
                'image': image.url if image else '',
                'detail_url': str(event.detail_url),
            })

        featured_event = (
            events.filter(is_featured=True).first()
            or events.filter(event_type=Event.EventType.EXTERNAL, date__gte=now()).order_by('date').first()
            or events.first()
        )
        context['featured_event'] = featured_event
        context['internal_events_count'] = events.filter(event_type=Event.EventType.INTERNAL).count()
        context['external_events_count'] = events.filter(event_type=Event.EventType.EXTERNAL).count()
        context['calendar_events'] = calendar_events
        return context


class EventDetailView(DetailView):
    template_name = 'frontend/events/details.html'
    model = Event

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if not obj.is_active:
            raise Http404("Event is not active")
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event = self.object
        context['title'] = event.title

        gallery_images = list(event.images.all())
        if event.featured_image:
            main_image = event.featured_image
        elif gallery_images:
            main_image = gallery_images[0].image
        else:
            main_image = None

        thumbnails = []
        seen_images = set()
        for gallery_image in gallery_images:
            image = gallery_image.image
            if image.name in seen_images:
                continue
            seen_images.add(image.name)
            thumbnails.append({
                'image': image,
                'is_main': bool(main_image and image.name == main_image.name),
            })

        if main_image and main_image.name not in seen_images:
            thumbnails.insert(0, {'image': main_image, 'is_main': True})
        elif main_image:
            main_thumbnail = next(
                image for image in thumbnails
                if image['image'].name == main_image.name
            )
            thumbnails.remove(main_thumbnail)
            thumbnails.insert(0, main_thumbnail)

        related_same_type = list(
            Event.objects.filter(is_active=True, event_type=event.event_type)
            .exclude(pk=event.pk)[:3]
        )
        if len(related_same_type) < 3:
            excluded_ids = [event.pk] + [item.pk for item in related_same_type]
            remaining = 3 - len(related_same_type)
            related_same_type.extend(
                Event.objects.filter(is_active=True).exclude(pk__in=excluded_ids)[:remaining]
            )

        context['event_main_image'] = main_image
        context['event_gallery_thumbnails'] = thumbnails
        context['event_highlights'] = event.highlights_list
        context['event_agenda_items'] = event.agenda_items.filter(is_active=True)
        context['event_speakers'] = event.speakers.filter(is_active=True)
        context['related_events'] = related_same_type

        return context


class BlogDetailView(DetailView):
    template_name = 'frontend/blogs/details.html'
    model = Blog

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.get_object().title

        context['categories'] = BlogCategory.objects.filter(is_active=True)
        context['blogs'] = Blog.objects.filter(is_active=True, category=self.object.category).exclude(id=self.object.id)[:3]
        return context
    

class BlogListView(ListView):
    template_name = 'frontend/blogs/list.html'
    model = Blog
    paginate_by = 10
    context_object_name = 'objects'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Blog Listing'
        context['categories'] = BlogCategory.objects.filter(is_active=True)
        return context


class PaymentView(TemplateView):
    template_name = 'frontend/payment.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Payment'

        context['about_payment'] = AboutPayment.objects.filter(is_active=True).first()
        return context


class OurPartnerView(CreateView):
    template_name = 'frontend/partners.html'
    model = Enquiry
    form_class = EnquiryForm
    success_url = reverse_lazy('partner')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Our Partners'

        context['about_partner'] = AboutPartner.objects.filter(is_active=True).first()
        return context
    
    def form_valid(self, form):
        msg = f"""
Enquiry For: Partner
Message:
{ form.instance.message }
""" 
        form.instance.message = msg
        form.instance.partner_enquiry = True
        response = super().form_valid(form)
        messages.success(self.request, "Your enquiry has been submitted successfully!")
        return response

    def form_invalid(self, form):
        messages.error(self.request, "There was an error submitting your enquiry. Please check the form and try again.")
        return super().form_invalid(form)