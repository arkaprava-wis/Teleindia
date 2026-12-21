from django.urls import path

from .views import *

urlpatterns = [
    path('payment/', PaymentView.as_view(), name='payment'),
    path('partner/', OurPartnerView.as_view(), name='partner'),

    path('gnoc/', AboutGNOCView.as_view(), name='gnoc'),
    path('offers/', OfferView.as_view(), name='offer'),
    path('faq/', FaqView.as_view(), name='faq'),
    path('contact-us/', ContactUsView.as_view(), name='contact_us'),
    path('about-us/', AboutUsView.as_view(), name='about'),
    path('news/', NewsView.as_view(), name='news'),
    path('career/', CareerView.as_view(), name='career'),
    path('events/', EventCalendarView.as_view(), name='events_calendar'),
    path('gallery/', EventListView.as_view(), name='gallery'),
    path('event/<slug:slug>/', EventDetailView.as_view(), name='event_detail'),
    path('terms-and-condition/', TermsAndConditionView.as_view(), name='terms_and_condition'),
    path('privacy-and-policy/', PrivacyPolicyView.as_view(), name='privacy_and_policy'),

    path('service/<slug:slug>/', ServiceDetailView.as_view(), name='service'),
    path('data-center/<slug:slug>/', DataCenterDetailView.as_view(), name='data_center'),

    path('blog/<slug:slug>/', BlogDetailView.as_view(), name='blog_detail'),
    path('blog/', BlogListView.as_view(), name='our_blogs'),

    path('', IndexView.as_view(), name='index'),
]