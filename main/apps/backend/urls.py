from django.urls import path

from .views import *


urlpatterns = [
    path('enquiries/', EnquiryListView.as_view(), name='enquiries'),
    path('job-applications/', JobApplicationListView.as_view(), name='job_applications'),

    # Offers
    path('offers-list/', OfferListView.as_view(), name='offers'),
    path('offer/create/', OfferCreateView.as_view(), name='offer_create'),
    path('offer/<int:pk>/update/', OfferUpdateView.as_view(), name='offer_update'),
    path('offer/<int:pk>/delete/', OfferDeleteView.as_view(), name='offer_delete'),
    path('offer/<int:pk>/status/', OfferStatusView.as_view(), name='offer_status'),

    # Faq
    path('faq-list/', FaqListView.as_view(), name='faq_list'),
    path('faq/create/', FaqCreateView.as_view(), name='faq_create'),
    path('faq/<int:pk>/update/', FaqUpdateView.as_view(), name='faq_update'),
    path('faq/<int:pk>/delete/', FaqDeleteView.as_view(), name='faq_delete'),
    path('faq/<int:pk>/status/', FaqStatusView.as_view(), name='faq_status'),

    # Gallery
    path('galleries/', GalleryListView.as_view(), name='galleries'),
    path('gallery/create/', GalleryCreateView.as_view(), name='gallery_create'),
    path('gallery/<int:pk>/update/', GalleryUpdateView.as_view(), name='gallery_update'),
    path('gallery/<int:pk>/delete/', GalleryDeleteView.as_view(), name='gallery_delete'),
    path('gallery/<int:pk>/status/', GalleryStatusView.as_view(), name='gallery_status'),

    # AboutGNOC
    path('about-gnoc/', AboutGNOCListView.as_view(), name='about_gnoc'),
    path('about-gnoc/create/', AboutGNOCCreateView.as_view(), name='about_gnoc_create'),
    path('about-gnoc/<int:pk>/update/', AboutGNOCUpdateView.as_view(), name='about_gnoc_update'),
    path('about-gnoc/<int:pk>/delete/', AboutGNOCDeleteView.as_view(), name='about_gnoc_delete'),
    path('about-gnoc/<int:pk>/status/', AboutGNOCStatusView.as_view(), name='about_gnoc_status'),

    # GNOCFeature
    path('gnoc-features/', GNOCFeatureListView.as_view(), name='gnoc_features'),
    path('gnoc-features/create/', GNOCFeatureCreateView.as_view(), name='gnoc_feature_create'),
    path('gnoc-features/<int:pk>/update/', GNOCFeatureUpdateView.as_view(), name='gnoc_feature_update'),
    path('gnoc-features/<int:pk>/delete/', GNOCFeatureDeleteView.as_view(), name='gnoc_feature_delete'),
    path('gnoc-features/<int:pk>/status/', GNOCFeatureStatusView.as_view(), name='gnoc_feature_status'),

    # AboutUs
    path('about-us-list/', AboutUsListView.as_view(), name='about_us_list'),
    path('about-us/create/', AboutUsCreateView.as_view(), name='about_us_create'),
    path('about-us/<int:pk>/update/', AboutUsUpdateView.as_view(), name='about_us_update'),
    path('about-us/<int:pk>/delete/', AboutUsDeleteView.as_view(), name='about_us_delete'),
    path('about-us/<int:pk>/status/', AboutUsStatusView.as_view(), name='about_us_status'),

    # OurTeam
    path('our-teams/', OurTeamListView.as_view(), name='our_teams'),
    path('our-teams/create/', OurTeamCreateView.as_view(), name='our_team_create'),
    path('our-teams/<int:pk>/update/', OurTeamUpdateView.as_view(), name='our_team_update'),
    path('our-teams/<int:pk>/delete/', OurTeamDeleteView.as_view(), name='our_team_delete'),
    path('our-teams/<int:pk>/status/', OurTeamStatusView.as_view(), name='our_team_status'),

    # AboutUsContent
    path('about-us-features/', AboutUsContentListView.as_view(), name='about_us_features'),
    path('about-us-features/create/', AboutUsContentCreateView.as_view(), name='about_us_feature_create'),
    path('about-us-features/<int:pk>/update/', AboutUsContentUpdateView.as_view(), name='about_us_feature_update'),
    path('about-us-features/<int:pk>/delete/', AboutUsContentDeleteView.as_view(), name='about_us_feature_delete'),
    path('about-us-features/<int:pk>/status/', AboutUsContentStatusView.as_view(), name='about_us_feature_status'),

    # BlogCategories
    path('blog-categories/', BlogCategoryListView.as_view(), name='blog_categories'),
    path('blog-categories/create/', BlogCategoryCreateView.as_view(), name='blog_category_create'),
    path('blog-categories/<int:pk>/update/', BlogCategoryUpdateView.as_view(), name='blog_category_update'),
    path('blog-categories/<int:pk>/delete/', BlogCategoryDeleteView.as_view(), name='blog_category_delete'),
    path('blog-categories/<int:pk>/status/', BlogCategoryStatusView.as_view(), name='blog_category_status'),

    # Blogs
    path('blogs/', BlogListView.as_view(), name='blogs'),
    path('blogs/create/', BlogCreateView.as_view(), name='blog_create'),
    path('blogs/<int:pk>/update/', BlogUpdateView.as_view(), name='blog_update'),
    path('blogs/<int:pk>/delete/', BlogDeleteView.as_view(), name='blog_delete'),
    path('blogs/<int:pk>/status/', BlogStatusView.as_view(), name='blog_status'),

    # TopHeaders
    path('top-headers/', TopHeaderListView.as_view(), name='top_headers'),
    path('top-headers/create/', TopHeaderCreateView.as_view(), name='top_header_create'),
    path('top-headers/<int:pk>/update/', TopHeaderUpdateView.as_view(), name='top_header_update'),
    path('top-headers/<int:pk>/delete/', TopHeaderDeleteView.as_view(), name='top_header_delete'),
    path('top-headers/<int:pk>/status/', TopHeaderStatusView.as_view(), name='top_header_status'),

    # Headers
    path('headers/', HeaderListView.as_view(), name='headers'),
    path('headers/create/', HeaderCreateView.as_view(), name='header_create'),
    path('headers/<int:pk>/update/', HeaderUpdateView.as_view(), name='header_update'),
    path('headers/<int:pk>/delete/', HeaderDeleteView.as_view(), name='header_delete'),
    path('headers/<int:pk>/status/', HeaderStatusView.as_view(), name='header_status'),

    # Headers
    path('why-us/', WhyDatasamudraListView.as_view(), name='why_us'),
    path('why-us/create/', WhyDatasamudraCreateView.as_view(), name='why_us_create'),
    path('why-us/<int:pk>/update/', WhyDatasamudraUpdateView.as_view(), name='why_us_update'),
    path('why-us/<int:pk>/delete/', WhyDatasamudraDeleteView.as_view(), name='why_us_delete'),
    path('why-us/<int:pk>/status/', WhyDatasamudraStatusView.as_view(), name='why_us_status'),

    # Footers
    path('footers/', FooterListView.as_view(), name='footers'),
    path('footers/create/', FooterCreateView.as_view(), name='footer_create'),
    path('footers/<int:pk>/update/', FooterUpdateView.as_view(), name='footer_update'),
    path('footers/<int:pk>/delete/', FooterDeleteView.as_view(), name='footer_delete'),
    path('footers/<int:pk>/status/', FooterStatusView.as_view(), name='footer_status'),
    path('footer-offices/', FooterOfficeLocationListView.as_view(), name='footer_offices'),
    path('footer-offices/create/', FooterOfficeLocationCreateView.as_view(), name='footer_office_create'),
    path('footer-offices/<int:pk>/update/', FooterOfficeLocationUpdateView.as_view(), name='footer_office_update'),
    path('footer-offices/<int:pk>/delete/', FooterOfficeLocationDeleteView.as_view(), name='footer_office_delete'),
    path('footer-offices/<int:pk>/status/', FooterOfficeLocationStatusView.as_view(), name='footer_office_status'),

    # Homepage CMS
    path('timeline/', TimelineManageView.as_view(), name='timeline_manage'),
    path('industries/', IndustriesManageView.as_view(), name='industries_manage'),
    path('homepage-settings/', HomepageSettingsListView.as_view(), name='homepage_settings'),
    path('homepage-settings/create/', HomepageSettingsCreateView.as_view(), name='homepage_settings_create'),
    path('homepage-settings/<int:pk>/update/', HomepageSettingsUpdateView.as_view(), name='homepage_settings_update'),
    path('homepage-settings/<int:pk>/delete/', HomepageSettingsDeleteView.as_view(), name='homepage_settings_delete'),
    path('homepage-settings/<int:pk>/status/', HomepageSettingsStatusView.as_view(), name='homepage_settings_status'),
    path('homepage-sections/', HomepageSectionListView.as_view(), name='homepage_sections'),
    path('homepage-sections/create/', HomepageSectionCreateView.as_view(), name='homepage_section_create'),
    path('homepage-sections/create/<str:section>/', HomepageSectionCreateView.as_view(), name='homepage_section_create_for'),
    path('homepage-sections/<int:pk>/update/', HomepageSectionUpdateView.as_view(), name='homepage_section_update'),
    path('homepage-sections/<int:pk>/delete/', HomepageSectionDeleteView.as_view(), name='homepage_section_delete'),
    path('homepage-sections/<int:pk>/status/', HomepageSectionStatusView.as_view(), name='homepage_section_status'),
    path('homepage-items/', HomepageItemListView.as_view(), name='homepage_items'),
    path('homepage-items/create/', HomepageItemCreateView.as_view(), name='homepage_item_create'),
    path('homepage-items/<int:pk>/update/', HomepageItemUpdateView.as_view(), name='homepage_item_update'),
    path('homepage-items/<int:pk>/delete/', HomepageItemDeleteView.as_view(), name='homepage_item_delete'),
    path('homepage-items/<int:pk>/status/', HomepageItemStatusView.as_view(), name='homepage_item_status'),
    
    # Banners
    path('banners/', BannerListView.as_view(), name='banners'),
    path('banners/create/', BannerCreateView.as_view(), name='banner_create'),
    path('banners/<int:pk>/update/', BannerUpdateView.as_view(), name='banner_update'),
    path('banners/<int:pk>/delete/', BannerDeleteView.as_view(), name='banner_delete'),
    path('banners/<int:pk>/status/', BannerStatusView.as_view(), name='banner_status'),
    
    # DataCenterServices
    path('data-center-services/', DataCenterServiceListView.as_view(), name='data_center_services'),
    path('data-center-services/create/', DataCenterServiceCreateView.as_view(), name='data_center_service_create'),
    path('data-center-services/<int:pk>/update/', DataCenterServiceUpdateView.as_view(), name='data_center_service_update'),
    path('data-center-services/<int:pk>/delete/', DataCenterServiceDeleteView.as_view(), name='data_center_service_delete'),
    path('data-center-services/<int:pk>/status/', DataCenterServiceStatusView.as_view(), name='data_center_service_status'),
    
    # CompanyProfiles
    path('company-profiles/', CompanyProfileListView.as_view(), name='company_profiles'),
    path('company-profiles/create/', CompanyProfileCreateView.as_view(), name='company_profile_create'),
    path('company-profiles/<int:pk>/update/', CompanyProfileUpdateView.as_view(), name='company_profile_update'),
    path('company-profiles/<int:pk>/delete/', CompanyProfileDeleteView.as_view(), name='company_profile_delete'),
    path('company-profiles/<int:pk>/status/', CompanyProfileStatusView.as_view(), name='company_profile_status'),
    
    # WorkWithUss
    path('work-with-us/', WorkWithUsListView.as_view(), name='work_with_us'),
    path('work-with-us/create/', WorkWithUsCreateView.as_view(), name='work_with_us_create'),
    path('work-with-us/<int:pk>/update/', WorkWithUsUpdateView.as_view(), name='work_with_us_update'),
    path('work-with-us/<int:pk>/delete/', WorkWithUsDeleteView.as_view(), name='work_with_us_delete'),
    path('work-with-us/<int:pk>/status/', WorkWithUsStatusView.as_view(), name='work_with_us_status'),
    
    # ExclusiveOffers
    path('exclusive-offers/', ExclusiveOfferListView.as_view(), name='exclusive_offers'),
    path('exclusive-offers/create/', ExclusiveOfferCreateView.as_view(), name='exclusive_offer_create'),
    path('exclusive-offers/<int:pk>/update/', ExclusiveOfferUpdateView.as_view(), name='exclusive_offer_update'),
    path('exclusive-offers/<int:pk>/delete/', ExclusiveOfferDeleteView.as_view(), name='exclusive_offer_delete'),
    path('exclusive-offers/<int:pk>/status/', ExclusiveOfferStatusView.as_view(), name='exclusive_offer_status'),
    
    # Facilities
    path('our-facilities/', FacilityListView.as_view(), name='facilities'),
    path('our-facilities/create/', FacilityCreateView.as_view(), name='facility_create'),
    path('our-facilities/<int:pk>/update/', FacilityUpdateView.as_view(), name='facility_update'),
    path('our-facilities/<int:pk>/delete/', FacilityDeleteView.as_view(), name='facility_delete'),
    path('our-facilities/<int:pk>/status/', FacilityStatusView.as_view(), name='facility_status'),

    # Jobs
    path('jobs/', JobListView.as_view(), name='jobs'),
    path('jobs/create/', JobCreateView.as_view(), name='job_create'),
    path('jobs/<int:pk>/update/', JobUpdateView.as_view(), name='job_update'),
    path('jobs/<int:pk>/delete/', JobDeleteView.as_view(), name='job_delete'),
    path('jobs/<int:pk>/status/', JobStatusView.as_view(), name='job_status'),
    path('jobs/<int:pk>/position/', JobPositionView.as_view(), name='job_position'),

    # JobInterestArea
    path('job-interest-areas/', JobInterestAreaListView.as_view(), name='job_areas'),
    path('job-interest-areas/create/', JobInterestAreaCreateView.as_view(), name='job_area_create'),
    path('job-interest-areas/<int:pk>/update/', JobInterestAreaUpdateView.as_view(), name='job_area_update'),
    path('job-interest-areas/<int:pk>/delete/', JobInterestAreaDeleteView.as_view(), name='job_area_delete'),
    path('job-interest-areas/<int:pk>/status/', JobInterestAreaStatusView.as_view(), name='job_area_status'),

    # Testimonials
    path('testimonials/', TestimonialListView.as_view(), name='testimonials'),
    path('testimonials/create/', TestimonialCreateView.as_view(), name='testimonial_create'),
    path('testimonials/<int:pk>/update/', TestimonialUpdateView.as_view(), name='testimonial_update'),
    path('testimonials/<int:pk>/delete/', TestimonialDeleteView.as_view(), name='testimonial_delete'),
    path('testimonials/<int:pk>/status/', TestimonialStatusView.as_view(), name='testimonial_status'),
    
    # Partners
    path('partners/', PartnerListView.as_view(), name='partners'),
    path('partners/create/', PartnerCreateView.as_view(), name='partner_create'),
    path('partners/<int:pk>/update/', PartnerUpdateView.as_view(), name='partner_update'),
    path('partners/<int:pk>/delete/', PartnerDeleteView.as_view(), name='partner_delete'),
    path('partners/<int:pk>/status/', PartnerStatusView.as_view(), name='partner_status'),
    
    # Certificates
    path('certificates/', CertificateListView.as_view(), name='certificates'),
    path('certificates/create/', CertificateCreateView.as_view(), name='certificate_create'),
    path('certificates/<int:pk>/update/', CertificateUpdateView.as_view(), name='certificate_update'),
    path('certificates/<int:pk>/delete/', CertificateDeleteView.as_view(), name='certificate_delete'),
    path('certificates/<int:pk>/status/', CertificateStatusView.as_view(), name='certificate_status'),
    
    # CallToActions
    path('call-to-actions/', CallToActionListView.as_view(), name='call_to_actions'),
    path('call-to-actions/create/', CallToActionCreateView.as_view(), name='call_to_action_create'),
    path('call-to-actions/<int:pk>/update/', CallToActionUpdateView.as_view(), name='call_to_action_update'),
    path('call-to-actions/<int:pk>/delete/', CallToActionDeleteView.as_view(), name='call_to_action_delete'),
    path('call-to-actions/<int:pk>/status/', CallToActionStatusView.as_view(), name='call_to_action_status'),
    
    # DataCenters
    path('data-centers/', DataCenterListView.as_view(), name='data_centers'),
    path('data-centers/create/', DataCenterCreateView.as_view(), name='data_center_create'),
    path('data-centers/<int:pk>/update/', DataCenterUpdateView.as_view(), name='data_center_update'),
    path('data-centers/<int:pk>/delete/', DataCenterDeleteView.as_view(), name='data_center_delete'),
    path('data-centers/<int:pk>/status/', DataCenterStatusView.as_view(), name='data_center_status'),
    
    # DataCenterFacilities
    path('data-center-facilities/', DataCenterFacilityListView.as_view(), name='data_center_facilities'),
    path('data-center-facilities/create/', DataCenterFacilityCreateView.as_view(), name='data_center_facility_create'),
    path('data-center-facilities/<int:pk>/update/', DataCenterFacilityUpdateView.as_view(), name='data_center_facility_update'),
    path('data-center-facilities/<int:pk>/delete/', DataCenterFacilityDeleteView.as_view(), name='data_center_facility_delete'),
    path('data-center-facilities/<int:pk>/status/', DataCenterFacilityStatusView.as_view(), name='data_center_facility_status'),
    
    # Brochures
    path('brochures/', BrochureListView.as_view(), name='brochures'),
    path('brochures/create/', BrochureCreateView.as_view(), name='brochure_create'),
    path('brochures/<int:pk>/update/', BrochureUpdateView.as_view(), name='brochure_update'),
    path('brochures/<int:pk>/delete/', BrochureDeleteView.as_view(), name='brochure_delete'),
    path('brochures/<int:pk>/status/', BrochureStatusView.as_view(), name='brochure_status'),
    
    # Services
    path('services/', ServiceListView.as_view(), name='services'),
    path('services/create/', ServiceCreateView.as_view(), name='service_create'),
    path('services/<int:pk>/update/', ServiceUpdateView.as_view(), name='service_update'),
    path('services/<int:pk>/delete/', ServiceDeleteView.as_view(), name='service_delete'),
    path('services/<int:pk>/status/', ServiceStatusView.as_view(), name='service_status'),
    
    # ServiceFeatures
    path('service-features/', ServiceFeatureListView.as_view(), name='service_features'),
    path('service-features/create/', ServiceFeatureCreateView.as_view(), name='service_feature_create'),
    path('service-features/<int:pk>/update/', ServiceFeatureUpdateView.as_view(), name='service_feature_update'),
    path('service-features/<int:pk>/delete/', ServiceFeatureDeleteView.as_view(), name='service_feature_delete'),
    path('service-features/<int:pk>/status/', ServiceFeatureStatusView.as_view(), name='service_feature_status'),
    
    # PrivacyPolicies
    path('privacy-policies/', PrivacyPolicyListView.as_view(), name='privacy_policies'),
    path('privacy-policies/create/', PrivacyPolicyCreateView.as_view(), name='privacy_policy_create'),
    path('privacy-policies/<int:pk>/update/', PrivacyPolicyUpdateView.as_view(), name='privacy_policy_update'),
    path('privacy-policies/<int:pk>/delete/', PrivacyPolicyDeleteView.as_view(), name='privacy_policy_delete'),
    path('privacy-policies/<int:pk>/status/', PrivacyPolicyStatusView.as_view(), name='privacy_policy_status'),
    
    # TermsAndConditions
    path('terms-and-conditions/', TermsAndConditionListView.as_view(), name='terms_and_conditions'),
    path('terms-and-conditions/create/', TermsAndConditionCreateView.as_view(), name='terms_and_condition_create'),
    path('terms-and-conditions/<int:pk>/update/', TermsAndConditionUpdateView.as_view(), name='terms_and_condition_update'),
    path('terms-and-conditions/<int:pk>/delete/', TermsAndConditionDeleteView.as_view(), name='terms_and_condition_delete'),
    path('terms-and-conditions/<int:pk>/status/', TermsAndConditionStatusView.as_view(), name='terms_and_condition_status'),
    
    # ContactUss
    path('contact-us/', ContactUsListView.as_view(), name='contact_uss'),
    path('contact-us/create/', ContactUsCreateView.as_view(), name='contact_us_create'),
    path('contact-us/<int:pk>/update/', ContactUsUpdateView.as_view(), name='contact_us_update'),
    path('contact-us/<int:pk>/delete/', ContactUsDeleteView.as_view(), name='contact_us_delete'),
    path('contact-us/<int:pk>/status/', ContactUsStatusView.as_view(), name='contact_us_status'),

    # ChatWithUs
    path('chat-with-us/', ChatWithUsListView.as_view(), name='chat_with_us'),
    path('chat-with-us/create/', ChatWithUsCreateView.as_view(), name='chat_with_us_create'),
    path('chat-with-us/<int:pk>/update/', ChatWithUsUpdateView.as_view(), name='chat_with_us_update'),
    path('chat-with-us/<int:pk>/delete/', ChatWithUsDeleteView.as_view(), name='chat_with_us_delete'),
    path('chat-with-us/<int:pk>/status/', ChatWithUsStatusView.as_view(), name='chat_with_us_status'),
    
    # SectionDataCenterService
    path('section-data-center-services/', SectionDataCenterServiceListView.as_view(), name='section_data_center_services'),
    path('section-data-center-services/create/', SectionDataCenterServiceCreateView.as_view(), name='section_data_center_service_create'),
    path('section-data-center-services/<int:pk>/update/', SectionDataCenterServiceUpdateView.as_view(), name='section_data_center_service_update'),
    path('section-data-center-services/<int:pk>/delete/', SectionDataCenterServiceDeleteView.as_view(), name='section_data_center_service_delete'),
    path('section-data-center-services/<int:pk>/status/', SectionDataCenterServiceStatusView.as_view(), name='section_data_center_service_status'),
    
    # SectionCompanyProfile
    path('section-company-profiles/', SectionCompanyProfileListView.as_view(), name='section_company_profiles'),
    path('section-company-profiles/create/', SectionCompanyProfileCreateView.as_view(), name='section_company_profile_create'),
    path('section-company-profiles/<int:pk>/update/', SectionCompanyProfileUpdateView.as_view(), name='section_company_profile_update'),
    path('section-company-profiles/<int:pk>/delete/', SectionCompanyProfileDeleteView.as_view(), name='section_company_profile_delete'),
    path('section-company-profiles/<int:pk>/status/', SectionCompanyProfileStatusView.as_view(), name='section_company_profile_status'),
    
    # SectionExclusiveOffer
    path('section-exclusive-offers/', SectionExclusiveOfferListView.as_view(), name='section_exclusive_offers'),
    path('section-exclusive-offers/create/', SectionExclusiveOfferCreateView.as_view(), name='section_exclusive_offer_create'),
    path('section-exclusive-offers/<int:pk>/update/', SectionExclusiveOfferUpdateView.as_view(), name='section_exclusive_offer_update'),
    path('section-exclusive-offers/<int:pk>/delete/', SectionExclusiveOfferDeleteView.as_view(), name='section_exclusive_offer_delete'),
    path('section-exclusive-offers/<int:pk>/status/', SectionExclusiveOfferStatusView.as_view(), name='section_exclusive_offer_status'),
    
    # SectionDatasamudraFacility
    path('section-datasamudra-facilities/', SectionDatasamudraFacilityListView.as_view(), name='section_datasamudra_facilities'),
    path('section-datasamudra-facilities/create/', SectionDatasamudraFacilityCreateView.as_view(), name='section_datasamudra_facility_create'),
    path('section-datasamudra-facilities/<int:pk>/update/', SectionDatasamudraFacilityUpdateView.as_view(), name='section_datasamudra_facility_update'),
    path('section-datasamudra-facilities/<int:pk>/delete/', SectionDatasamudraFacilityDeleteView.as_view(), name='section_datasamudra_facility_delete'),
    path('section-datasamudra-facilities/<int:pk>/status/', SectionDatasamudraFacilityStatusView.as_view(), name='section_datasamudra_facility_status'),
    
    # SectionOurCertificate
    path('section-our-certificates/', SectionOurCertificateListView.as_view(), name='section_our_certificates'),
    path('section-our-certificates/create/', SectionOurCertificateCreateView.as_view(), name='section_our_certificate_create'),
    path('section-our-certificates/<int:pk>/update/', SectionOurCertificateUpdateView.as_view(), name='section_our_certificate_update'),
    path('section-our-certificates/<int:pk>/delete/', SectionOurCertificateDeleteView.as_view(), name='section_our_certificate_delete'),
    path('section-our-certificates/<int:pk>/status/', SectionOurCertificateStatusView.as_view(), name='section_our_certificate_status'),
    
    # SectionPartnerExperience
    path('section-partner-experiences/', SectionPartnerExperienceListView.as_view(), name='section_partner_experiences'),
    path('section-partner-experiences/create/', SectionPartnerExperienceCreateView.as_view(), name='section_partner_experience_create'),
    path('section-partner-experiences/<int:pk>/update/', SectionPartnerExperienceUpdateView.as_view(), name='section_partner_experience_update'),
    path('section-partner-experiences/<int:pk>/delete/', SectionPartnerExperienceDeleteView.as_view(), name='section_partner_experience_delete'),
    path('section-partner-experiences/<int:pk>/status/', SectionPartnerExperienceStatusView.as_view(), name='section_partner_experience_status'),
    
    # SectionClientSay
    path('section-client-says/', SectionClientSayListView.as_view(), name='section_client_says'),
    path('section-client-says/create/', SectionClientSayCreateView.as_view(), name='section_client_say_create'),
    path('section-client-says/<int:pk>/update/', SectionClientSayUpdateView.as_view(), name='section_client_say_update'),
    path('section-client-says/<int:pk>/delete/', SectionClientSayDeleteView.as_view(), name='section_client_say_delete'),
    path('section-client-says/<int:pk>/status/', SectionClientSayStatusView.as_view(), name='section_client_say_status'),
    
    # SectionBlog
    path('section-blogs/', SectionBlogListView.as_view(), name='section_blogs'),
    path('section-blogs/create/', SectionBlogCreateView.as_view(), name='section_blog_create'),
    path('section-blogs/<int:pk>/update/', SectionBlogUpdateView.as_view(), name='section_blog_update'),
    path('section-blogs/<int:pk>/delete/', SectionBlogDeleteView.as_view(), name='section_blog_delete'),
    path('section-blogs/<int:pk>/status/', SectionBlogStatusView.as_view(), name='section_blog_status'),
    
    # SectionWhyDatasamudra
    path('section-why-us/', SectionWhyDatasamudraListView.as_view(), name='section_why_uss'),
    path('section-why-us/create/', SectionWhyDatasamudraCreateView.as_view(), name='section_why_us_create'),
    path('section-why-us/<int:pk>/update/', SectionWhyDatasamudraUpdateView.as_view(), name='section_why_us_update'),
    path('section-why-us/<int:pk>/delete/', SectionWhyDatasamudraDeleteView.as_view(), name='section_why_us_delete'),
    path('section-why-us/<int:pk>/status/', SectionWhyDatasamudraStatusView.as_view(), name='section_why_us_status'),

    # AboutCareer
    path('about-career-list/', AboutCareerListView.as_view(), name='about_career_list'),
    path('about-career/create/', AboutCareerCreateView.as_view(), name='about_career_create'),
    path('about-career/<int:pk>/update/', AboutCareerUpdateView.as_view(), name='about_career_update'),
    path('about-career/<int:pk>/delete/', AboutCareerDeleteView.as_view(), name='about_career_delete'),
    path('about-career/<int:pk>/status/', AboutCareerStatusView.as_view(), name='about_career_status'),

    # AboutOffer
    path('about-offer-list/', AboutOfferListView.as_view(), name='about_offer_list'),
    path('about-offer/create/', AboutOfferCreateView.as_view(), name='about_offer_create'),
    path('about-offer/<int:pk>/update/', AboutOfferUpdateView.as_view(), name='about_offer_update'),
    path('about-offer/<int:pk>/delete/', AboutOfferDeleteView.as_view(), name='about_offer_delete'),
    path('about-offer/<int:pk>/status/', AboutOfferStatusView.as_view(), name='about_offer_status'),

    # AboutPayment
    path('about-payment-list/', AboutPaymentListView.as_view(), name='about_payment_list'),
    path('about-payment/create/', AboutPaymentCreateView.as_view(), name='about_payment_create'),
    path('about-payment/<int:pk>/update/', AboutPaymentUpdateView.as_view(), name='about_payment_update'),
    path('about-payment/<int:pk>/delete/', AboutPaymentDeleteView.as_view(), name='about_payment_delete'),
    path('about-payment/<int:pk>/status/', AboutPaymentStatusView.as_view(), name='about_payment_status'),

    # AboutFaq
    path('about-faq-list/', AboutFaqListView.as_view(), name='about_faq_list'),
    path('about-faq/create/', AboutFaqCreateView.as_view(), name='about_faq_create'),
    path('about-faq/<int:pk>/update/', AboutFaqUpdateView.as_view(), name='about_faq_update'),
    path('about-faq/<int:pk>/delete/', AboutFaqDeleteView.as_view(), name='about_faq_delete'),
    path('about-faq/<int:pk>/status/', AboutFaqStatusView.as_view(), name='about_faq_status'),

    # AboutBrochure
    path('about-brochure-list/', AboutBrochureListView.as_view(), name='about_brochure_list'),
    path('about-brochure/create/', AboutBrochureCreateView.as_view(), name='about_brochure_create'),
    path('about-brochure/<int:pk>/update/', AboutBrochureUpdateView.as_view(), name='about_brochure_update'),
    path('about-brochure/<int:pk>/delete/', AboutBrochureDeleteView.as_view(), name='about_brochure_delete'),
    path('about-brochure/<int:pk>/status/', AboutBrochureStatusView.as_view(), name='about_brochure_status'),

    # AboutContactUs
    path('about-contact-us-list/', AboutContactUsListView.as_view(), name='about_contact_us_list'),
    path('about-contact-us/create/', AboutContactUsCreateView.as_view(), name='about_contact_us_create'),
    path('about-contact-us/<int:pk>/update/', AboutContactUsUpdateView.as_view(), name='about_contact_us_update'),
    path('about-contact-us/<int:pk>/delete/', AboutContactUsDeleteView.as_view(), name='about_contact_us_delete'),
    path('about-contact-us/<int:pk>/status/', AboutContactUsStatusView.as_view(), name='about_contact_us_status'),

    # AboutDatasamudra
    path('about-datasamudra-list/', AboutDatasamudraListView.as_view(), name='about_datasamudra_list'),
    path('about-datasamudra/create/', AboutDatasamudraCreateView.as_view(), name='about_datasamudra_create'),
    path('about-datasamudra/<int:pk>/update/', AboutDatasamudraUpdateView.as_view(), name='about_datasamudra_update'),
    path('about-datasamudra/<int:pk>/delete/', AboutDatasamudraDeleteView.as_view(), name='about_datasamudra_delete'),
    path('about-datasamudra/<int:pk>/status/', AboutDatasamudraStatusView.as_view(), name='about_datasamudra_status'),

    # AboutGallery
    path('about-gallery-list/', AboutGalleryListView.as_view(), name='about_gallery_list'),
    path('about-gallery/create/', AboutGalleryCreateView.as_view(), name='about_gallery_create'),
    path('about-gallery/<int:pk>/update/', AboutGalleryUpdateView.as_view(), name='about_gallery_update'),
    path('about-gallery/<int:pk>/delete/', AboutGalleryDeleteView.as_view(), name='about_gallery_delete'),
    path('about-gallery/<int:pk>/status/', AboutGalleryStatusView.as_view(), name='about_gallery_status'),

    # AboutPartner
    path('about-partner-list/', AboutPartnerListView.as_view(), name='about_partner_list'),
    path('about-partner/create/', AboutPartnerCreateView.as_view(), name='about_partner_create'),
    path('about-partner/<int:pk>/update/', AboutPartnerUpdateView.as_view(), name='about_partner_update'),
    path('about-partner/<int:pk>/delete/', AboutPartnerDeleteView.as_view(), name='about_partner_delete'),
    path('about-partner/<int:pk>/status/', AboutPartnerStatusView.as_view(), name='about_partner_status'),

    # Event
    path('event-list/', EventListView.as_view(), name='event_list'),
    path('event/create/', EventCreateView.as_view(), name='event_create'),
    path('event/<int:pk>/update/', EventUpdateView.as_view(), name='event_update'),
    path('event/<int:pk>/delete/', EventDeleteView.as_view(), name='event_delete'),
    path('event/<int:pk>/status/', EventStatusView.as_view(), name='event_status'),


    # SeoMetaData
    path('seo-meta-data/', SeoMetaDataCreateView.as_view(), name='seo_meta_data_create'),
    path('seo-meta-data/<int:pk>/update/', SeoMetaDataUpdateView.as_view(), name='seo_meta_data_update'),
    
]