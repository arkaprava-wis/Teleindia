from django.contrib import admin

from .models import *


@admin.register(TopHeader)
class TopHeaderAdmin(admin.ModelAdmin):
    pass


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    pass


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    pass


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    pass


@admin.register(Header)
class HeaderAdmin(admin.ModelAdmin):
    list_display = ('title', 'parent')


@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    pass


@admin.register(DataCenterService)
class DataCenterServiceAdmin(admin.ModelAdmin):
    pass


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    pass


@admin.register(ExclusiveOffer)
class ExclusiveOfferAdmin(admin.ModelAdmin):
    pass


@admin.register(ContactUs)
class ContactUsAdmin(admin.ModelAdmin):
    pass


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    pass


@admin.register(WhyDatasamudra)
class WhyDatasamudraAdmin(admin.ModelAdmin):
    pass


@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    pass


@admin.register(DataCenter)
class DataCenterAdmin(admin.ModelAdmin):
    pass


@admin.register(DataCenterFacility)
class DataCenterFacilityAdmin(admin.ModelAdmin):
    pass


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    pass


@admin.register(CallToAction)
class CallToActionAdmin(admin.ModelAdmin):
    pass


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    pass


@admin.register(OurTeam)
class OurTeamAdmin(admin.ModelAdmin):
    pass


@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    pass


@admin.register(AboutUsContent)
class AboutUsContentAdmin(admin.ModelAdmin):
    pass


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    pass


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    pass


@admin.register(WorkWithUs)
class WorkWithUsAdmin(admin.ModelAdmin):
    pass


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    pass


@admin.register(Brochure)
class BrochureAdmin(admin.ModelAdmin):
    pass


@admin.register(PrivacyPolicy)
class PrivacyPolicyAdmin(admin.ModelAdmin):
    pass


@admin.register(TermsAndCondition)
class TermsAndConditionAdmin(admin.ModelAdmin):
    pass


@admin.register(AboutGNOC)
class AboutGNOCAdmin(admin.ModelAdmin):
    pass


@admin.register(GNOCFeature)
class GNOCFeatureAdmin(admin.ModelAdmin):
    pass


@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    pass


@admin.register(JobInterestArea)
class JobInterestAreaAdmin(admin.ModelAdmin):
    pass


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    pass


# Sections

@admin.register(SectionBlog)
class SectionBlogAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionClientSay)
class SectionClientSayAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionPartnerExperience)
class SectionPartnerExperienceAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionOurCertificate)
class SectionOurCertificateAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionDatasamudraFacility)
class SectionDatasamudraFacilityAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionExclusiveOffer)
class SectionExclusiveOfferAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionWhyDatasamudra)
class SectionWhyDatasamudraAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionCompanyProfile)
class SectionCompanyProfileAdmin(admin.ModelAdmin):
    pass

@admin.register(SectionDataCenterService)
class SectionDataCenterServiceAdmin(admin.ModelAdmin):
    pass
