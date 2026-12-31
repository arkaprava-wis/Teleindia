from django import forms
from django.core.exceptions import ValidationError
from django.forms import inlineformset_factory
from ckeditor.widgets import CKEditorWidget

from .models import *


class EnquiryForm(forms.ModelForm):

    class Meta:
        model = Enquiry
        fields = ('name', 'email', 'phone', 'message')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Full Name'
        })
        self.fields['email'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Email Address'
        })
        self.fields['phone'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Contact Number'
        })
        self.fields['message'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Message',
            'rows': 4
        })


class JobForm(forms.ModelForm):

    class Meta:
        model = Job
        fields = ('title', 'location', 'experience', 'content',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['location'].widget.attrs.update({'class':'form-control',})
        self.fields['experience'].widget.attrs.update({'class':'form-control',})
        self.fields['content'].widget.attrs.update({'class':'form-control', 'rows': 4})


class JobInterestAreaForm(forms.ModelForm):

    class Meta:
        model = JobInterestArea
        fields = ('name',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({'class':'form-control',})


class JobApplicationForm(forms.ModelForm):

    class Meta:
        model = JobApplication
        fields = ('full_name', 'email_address', 'phone_number', 'interest_area', 'resume', 'job')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['full_name'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Enter your name'
        })
        self.fields['email_address'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Enter your email'
        })
        self.fields['phone_number'].widget.attrs.update({
            'class':'form-control', 'placeholder': 'Enter your phone number'
        })
        self.fields['interest_area'].widget.attrs.update({
            'class':'form-select',
        })
        self.fields['interest_area'].empty_label = None
        self.fields['resume'].widget.attrs.update({
            'class':'form-control', 'accept': 'application/pdf'
        })
        self.fields['job'].widget.attrs.update({
            'class':'form-select',
        })


class TestimonialForm(forms.ModelForm):

    class Meta:
        model = Testimonial
        fields = ('client_name', 'client_position', 'client_avatar', 'quote',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['client_name'].widget.attrs.update({'class':'form-control',})
        self.fields['client_position'].widget.attrs.update({'class':'form-control',})
        self.fields['client_avatar'].widget.attrs.update({'class':'form-control',})
        self.fields['client_avatar'].required = True
        self.fields['quote'].widget.attrs.update({'class':'form-control', 'rows': 4})


class PartnerForm(forms.ModelForm):

    class Meta:
        model = Partner
        fields = ('title', 'image',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class CertificateForm(forms.ModelForm):

    class Meta:
        model = Certificate
        fields = ('title', 'image',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class CallToActionForm(forms.ModelForm):

    class Meta:
        model = CallToAction
        fields = ('title', 'description', 'nav_text', 'nav_link', 'image')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['description'].widget.attrs.update({'class':'form-control', 'rows': 2})
        self.fields['nav_text'].widget.attrs.update({'class':'form-control',})
        self.fields['nav_link'].widget.attrs.update({'class':'form-control',})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class TopHeaderForm(forms.ModelForm):

    class Meta:
        model = TopHeader
        fields = ('title', 'url', 'order')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['url'].widget.attrs.update({'class':'form-control',})
        self.fields['order'].widget.attrs.update({'class':'form-control',})


class HeaderForm(forms.ModelForm):

    class Meta:
        model = Header
        fields = ('title', 'parent', 'link', 'description', 'menu_key', 'order', 'is_animated')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['link'].widget.attrs.update({'class':'form-control',})
        self.fields['description'].widget.attrs.update({'class':'form-control',})
        self.fields['menu_key'].disabled = True
        self.fields['menu_key'].required = False
        self.fields['order'].widget.attrs.update({'class':'form-control',})
        self.fields['parent'].widget.attrs.update({'class':'form-select',})
        self.fields['parent'].empty_label = 'Select'
        self.fields['parent'].queryset = Header.objects.filter(parent__isnull=True)
        if self.instance.pk:
            self.fields['parent'].queryset = self.fields['parent'].queryset.exclude(pk=self.instance.pk)
        self.fields['is_animated'].widget.attrs.update({'class':'form-check',})

    def clean(self):
        cleaned_data = super().clean()
        parent = cleaned_data.get('parent')
        if parent and parent.parent_id:
            self.add_error('parent', 'A dropdown child cannot be used as a parent.')
        return cleaned_data


class FooterForm(forms.ModelForm):

    class Meta:
        model = Footer
        fields = ('title', 'parent', 'link', 'section_key', 'menu_key', 'order',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class':'form-control',})
        self.fields['link'].widget.attrs.update({'class':'form-control',})
        self.fields['parent'].widget.attrs.update({'class':'form-select',})
        self.fields['parent'].empty_label = 'Select'
        self.fields['section_key'].widget.attrs.update({'class':'form-select',})
        self.fields['menu_key'].widget.attrs.update({'class':'form-control',})
        self.fields['order'].widget.attrs.update({'class':'form-control',})


class FooterOfficeLocationForm(forms.ModelForm):

    class Meta:
        model = FooterOfficeLocation
        fields = ('region', 'office_type', 'location', 'address', 'phone', 'link', 'order',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class HomepageSettingsForm(forms.ModelForm):
    class Meta:
        model = HomepageSettings
        fields = ('page_name', 'page_title', 'meta_title', 'meta_description', 'og_image', 'canonical_url', 'is_published')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class HomepageSectionForm(forms.ModelForm):
    class Meta:
        model = HomepageSection
        fields = (
            'section_key', 'eyebrow', 'heading', 'subheading', 'description', 'supporting_text',
            'image', 'image_alt', 'primary_cta_text', 'primary_cta_url',
            'secondary_cta_text', 'secondary_cta_url', 'is_active',
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if field == self.fields.get('is_active'):
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})
        if 'section_key' in self.fields:
            self.fields['section_key'].widget = forms.HiddenInput()


class ServicesSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'primary_cta_text', 'primary_cta_url', 'is_active')
        widgets = {
            'description': CKEditorWidget(),
        }
        labels = {
            'heading': 'Solutions & Services heading',
            'description': 'Solutions & Services introduction',
            'primary_cta_text': 'CTA button text',
            'primary_cta_url': 'CTA button URL',
        }


class CoreCapabilitiesSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'subheading', 'description', 'primary_cta_text', 'primary_cta_url', 'is_active')
        labels = {'heading': 'Core Capabilities heading', 'subheading': 'Core Capabilities subheading', 'description': 'Core Capabilities description'}


class CompanyProfileSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'supporting_text', 'image', 'image_alt', 'primary_cta_text', 'primary_cta_url', 'is_active')
        labels = {'heading': 'Who We Are heading', 'description': 'Who We Are paragraph 1', 'supporting_text': 'Who We Are paragraph 2'}


class TimelineSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'supporting_text', 'is_active')
        widgets = {
            'description': CKEditorWidget(),
            'supporting_text': CKEditorWidget(),
        }
        labels = {
            'heading': 'Heading',
            'description': 'Introduction (Paragraph 1)',
            'supporting_text': 'Supporting Text (Paragraph 2)',
        }


class TimelineMilestoneForm(forms.ModelForm):
    class Meta:
        model = HomepageItem
        fields = ('date_label', 'title', 'icon', 'order', 'is_active')
        labels = {
            'date_label': 'Year',
            'title': 'Milestone Title',
            'icon': 'Icon',
            'order': 'Order',
            'is_active': 'Active',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['date_label'].required = True
        self.fields['date_label'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. 2006'})
        self.fields['title'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. Bangalore Headquarters'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. landmark, globe, award'})
        self.fields['order'].widget.attrs.update({'class': 'form-control', 'min': 0})
        self.fields['is_active'].widget.attrs.update({'class': 'form-check-input'})


class WhyChooseUsSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'primary_cta_text', 'primary_cta_url', 'is_active')
        labels = {'heading': 'Why Choose Us heading', 'description': 'Why Choose Us introduction', 'primary_cta_text': 'Why Choose Us CTA label'}


class VisionMissionSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'vision_heading', 'vision_description', 'mission_heading', 'mission_description', 'is_active')
        labels = {'heading': 'Vision & Mission section heading'}


class IndustriesSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'primary_cta_text', 'primary_cta_url', 'is_active')
        widgets = {
            'description': CKEditorWidget(),
        }
        labels = {
            'heading': 'Heading',
            'description': 'Description',
            'primary_cta_text': 'Button Text',
            'primary_cta_url': 'Button URL',
        }


class IndustryCardForm(forms.ModelForm):
    class Meta:
        model = HomepageItem
        fields = ('title', 'description', 'icon', 'url', 'order', 'is_active')
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
        }
        labels = {
            'title': 'Industry Name',
            'description': 'Short Description',
            'icon': 'Icon',
            'url': 'Link URL',
            'order': 'Order',
            'is_active': 'Active',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. Telecom Operators'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 2, 'placeholder': 'Short summary shown on the homepage card'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. activity, cpu, building, shield, zap'})
        self.fields['url'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. /industries/'})
        self.fields['order'].widget.attrs.update({'class': 'form-control', 'min': 0})
        self.fields['is_active'].widget.attrs.update({'class': 'form-check-input'})


class FeaturedProjectsSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = (
            'section_key',
            'heading',
            'description',
            'supporting_text',
            'image',
            'image_alt',
            'primary_cta_text',
            'primary_cta_url',
            'secondary_cta_text',
            'secondary_cta_url',
            'is_active',
        )
        labels = {
            'heading': 'Featured Projects heading',
            'image': 'Featured Projects image',
            'image_alt': 'Image alt text',
        }


class InsightsSectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'heading', 'description', 'primary_cta_text', 'primary_cta_url', 'is_active')
        labels = {'heading': 'News & Insights heading', 'description': 'News & Insights introduction'}


class ContactCTASectionForm(HomepageSectionForm):
    class Meta(HomepageSectionForm.Meta):
        fields = ('section_key', 'eyebrow', 'heading', 'description', 'image', 'image_alt', 'primary_cta_text', 'primary_cta_url', 'is_active')
        labels = {'eyebrow': 'Contact CTA eyebrow', 'heading': 'Contact CTA heading', 'description': 'Contact CTA description'}


class HomepageItemForm(forms.ModelForm):
    class Meta:
        model = HomepageItem
        fields = ('section', 'title', 'subtitle', 'description', 'image', 'icon', 'url', 'date_label', 'order', 'is_active')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class BlogCategoryForm(forms.ModelForm):

    class Meta:
        model = BlogCategory
        fields = ('name',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({'class':'form-control',})



class BlogForm(forms.ModelForm):    
    class Meta:
        model = Blog
        fields = ('title', 'category', 'short_content', 'content', 'author', 'image')
        widgets = {
            'content': CKEditorWidget(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].empty_label = None
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['category'].widget.attrs.update({'class': 'form-select'})
        self.fields['short_content'].widget.attrs.update({'class': 'form-control', 'rows': 3})
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['author'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class': 'form-control', 'accept': '.jpg,/* .png, image/jpeg, image/png'})


class BannerForm(forms.ModelForm):    
    class Meta:
        model = Banner
        fields = ('title', 'subtitle', 'content', 'features', 'image', 'video', 'type', 'button1_text', 'button1_url', 'button2_text', 'button2_url', 'order')
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4}),
        }


    def __init__(self, *args, **kwargs):
        banner_type = kwargs.pop('banner_type', None)
        super().__init__(*args, **kwargs)

        if banner_type is not None:  
            self.fields['type'].initial = banner_type

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['features'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['image'].widget.attrs.update({'class': 'form-control'})
        self.fields['video'].widget.attrs.update({'class': 'form-control'})
        self.fields['type'].widget.attrs.update({'class': 'form-select'})
        self.fields['button1_text'].widget.attrs.update({'class': 'form-control'})
        self.fields['button1_url'].widget.attrs.update({'class': 'form-control'})
        self.fields['button2_text'].widget.attrs.update({'class': 'form-control'})
        self.fields['button2_url'].widget.attrs.update({'class': 'form-control'})
        self.fields['order'].widget.attrs.update({'class': 'form-control'})
        self.fields['title'].label = 'Hero heading'
        self.fields['subtitle'].label = 'Hero subheading'
        self.fields['content'].label = 'Hero supporting text'
        self.fields['video'].label = 'Hero background video'
        self.fields['video'].help_text = "Leave blank on additional slides to reuse the first slide's video."
        self.fields['button1_text'].label = 'Primary CTA text'
        self.fields['button1_url'].label = 'Primary CTA URL'
        self.fields['button2_text'].label = 'Secondary CTA text'
        self.fields['button2_url'].label = 'Secondary CTA URL'
        self.fields['order'].label = 'Slide order'

        if banner_type is None and self.instance:
            del self.fields['type']

        if banner_type == Banner.Category.VIDEO:
            del self.fields['image']
            del self.fields['features']
            self.fields['video'].required = False
            self.fields['subtitle'].required = True
        
        elif banner_type == Banner.Category.IMAGE:
            del self.fields['video']
            del self.fields['features']
            self.fields['image'].required=True
            self.fields['subtitle'].required=True

        
        elif banner_type == Banner.Category.FEATURE:
            del self.fields['video']
            del self.fields['button1_text']
            del self.fields['button1_url']
            del self.fields['button2_text']
            del self.fields['button2_url']
            self.fields['image'].required=True
            self.fields['subtitle'].required=True

    def clean(self):
        cleaned_data = super().clean()
        cleaned_data['type'] = Banner.Category.VIDEO
        return cleaned_data


class DataCenterServiceForm(forms.ModelForm):    
    class Meta:
        model = DataCenterService
        fields = ('title', 'description', 'url', 'icon', 'order')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['url'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control', 'accept': 'video/*'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['order'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].required = True


class CompanyProfileForm(forms.ModelForm):    
    class Meta:
        model = CompanyProfile
        fields = ('title', 'description', 'icon',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})



class ExclusiveOfferForm(forms.ModelForm):    
    class Meta:
        model = ExclusiveOffer
        fields = ('title', 'description', 'icon', 'button_text', 'button_link')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['button_text'].widget.attrs.update({'class': 'form-control'})
        self.fields['button_link'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})


class FacilityForm(forms.ModelForm):    
    class Meta:
        model = Facility
        fields = ('title', 'description', 'image')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class FaqForm(forms.ModelForm):    
    class Meta:
        model = Faq
        fields = ('title', 'description',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})


class WorkWithUsForm(forms.ModelForm):    
    class Meta:
        model = WorkWithUs
        fields = ('title', 'description', 'icon',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})


class AboutGNOCForm(forms.ModelForm):    
    class Meta:
        model = AboutGNOC
        fields = ('title', 'description', 'image', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'description': CKEditorWidget(),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})

class GNOCFeatureForm(forms.ModelForm):    
    class Meta:
        model = GNOCFeature
        fields = ('title', 'description', 'icon',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})


class GalleryForm(forms.ModelForm):    
    class Meta:
        model = Gallery
        fields = ('image',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['image'].widget.attrs.update({'class': 'form-control'})


class OurTeamForm(forms.ModelForm):    
    class Meta:
        model = OurTeam
        fields = ('name', 'position', 'image',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({'class': 'form-control'})
        self.fields['position'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].required=True


class AboutUsForm(forms.ModelForm):    
    class Meta:
        model = AboutUs
        fields = ('title', 'description', 'image', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'description': CKEditorWidget(),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class AboutUsContentForm(forms.ModelForm):    
    class Meta:
        model = AboutUsContent
        fields = ('title', 'description', 'icon', 'is_full')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['is_full'].widget.attrs.update({'class': 'form-check'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})


class WhyDatasamudraForm(forms.ModelForm):    
    class Meta:
        model = WhyDatasamudra
        fields = ('title', 'description', 'icon')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})


class OfferForm(forms.ModelForm):    
    class Meta:
        model = Offer
        fields = ('title', 'description', 'icon', 'code', 'service', 'image', 'is_popup')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['code'].widget.attrs.update({'class': 'form-control'})
        self.fields['is_popup'].widget.attrs.update({'class': 'form-check'})
        self.fields['service'].widget.attrs.update({'class': 'form-select'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['image'].widget.attrs.update({'class': 'form-control', 'accept': '.jpg,/* .png, image/jpeg, image/png'})
        self.fields['service'].empty_label = 'Select'


class DataCenterForm(forms.ModelForm):    
    class Meta:
        model = DataCenter
        fields = ('name', 'title', 'description', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'description': CKEditorWidget(),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({'class': 'form-control'})
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class DataCenterFacilityForm(forms.ModelForm):    
    class Meta:
        model = DataCenterFacility
        fields = ('data_center', 'title', 'description','icon')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['data_center'].widget.attrs.update({'class': 'form-select'})
        self.fields['data_center'].empty_label = None


class BrochureForm(forms.ModelForm):

    class Meta:
        model = Brochure
        fields = ('title', 'description', 'file', 'link')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['file'].widget.attrs.update({'class': 'form-control', 'accept': 'application/pdf'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['link'].widget.attrs.update({'class': 'form-control'})


class ServiceForm(forms.ModelForm):

    class Meta:
        model = Service
        fields = ('name', 'title', 'short_desc', 'icon', 'order', 'description', 'banner', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'short_desc': forms.Textarea(attrs={'rows': 3}),
            'banner': forms.FileInput(attrs={'accept': 'image/*'}),
        }


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['name'].widget.attrs.update({'class': 'form-control'})
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['short_desc'].widget.attrs.update({'class': 'form-control', 'rows': 3, 'placeholder': 'Concise summary shown on homepage service card'})
        self.fields['icon'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. cpu, anchor, settings, layers'})
        self.fields['order'].widget.attrs.update({'class': 'form-control', 'min': 0})
        self.fields['banner'].widget.attrs.update({'class': 'form-control', 'accept': 'image/*'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})

    def save(self, commit=True):
        instance = super().save(commit=False)
        if self.data.get('banner-clear') in ('1', 'on') and not self.files.get('banner'):
            if instance.banner:
                instance.banner.delete(save=False)
            instance.banner = None
        if commit:
            instance.save()
        return instance


class ServiceFeatureForm(forms.ModelForm):

    class Meta:
        model = ServiceFeature
        fields = ('service', 'title', 'description',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 6})
        self.fields['service'].widget.attrs.update({'class': 'form-select'})
        self.fields['service'].empty_label = None


class PrivacyPolicyForm(forms.ModelForm):

    class Meta:
        model = PrivacyPolicy
        fields = ('content', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'content': CKEditorWidget(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 12})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control',})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control',})


class TermsAndConditionForm(forms.ModelForm):

    class Meta:
        model = TermsAndCondition
        fields = ('content', 'breadcrumb_title', 'breadcrumb_desc')
        widgets = {
            'content': CKEditorWidget(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['content'].widget.attrs.update({'class': 'form-control', 'rows': 12})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control',})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control',})


class ContactUsForm(forms.ModelForm):

    class Meta:
        model = ContactUs
        fields = (
            'phone_number', 'email_address', 'global_presence', 'address', 'website_address', 'is_footer',
            'twitter_url', 'facebook_url', 'linkedin_url', 'instagram_url',
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['phone_number'].widget.attrs.update({'class': 'form-control'})
        self.fields['email_address'].widget.attrs.update({'class': 'form-control'})
        self.fields['global_presence'].widget.attrs.update({'class': 'form-control'})
        self.fields['address'].widget.attrs.update({'class': 'form-control'})
        self.fields['website_address'].widget.attrs.update({'class': 'form-control'})
        self.fields['is_footer'].widget.attrs.update({'class': 'form-check'})
        self.fields['twitter_url'].widget.attrs.update({'class': 'form-control'})
        self.fields['facebook_url'].widget.attrs.update({'class': 'form-control'})
        self.fields['linkedin_url'].widget.attrs.update({'class': 'form-control'})
        self.fields['instagram_url'].widget.attrs.update({'class': 'form-control'})


class ChatWithUsForm(forms.ModelForm):

    class Meta:
        model = ChatWithUs
        fields = ('number',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['number'].widget.attrs.update({'class': 'form-control'})


class SectionDataCenterServiceForm(forms.ModelForm):

    class Meta:
        model = SectionDataCenterService
        fields = ('title', 'subtitle',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})


class SectionCompanyProfileForm(forms.ModelForm):

    class Meta:
        model = SectionCompanyProfile
        fields = ('title', 'subtitle', 'image')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class SectionExclusiveOfferForm(forms.ModelForm):

    class Meta:
        model = SectionExclusiveOffer
        fields = ('title', 'subtitle', 'image')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})
        self.fields['image'].widget.attrs.update({'class':'form-control',})


class SectionDatasamudraFacilityForm(forms.ModelForm):

    class Meta:
        model = SectionDatasamudraFacility
        fields = ('title', 'subtitle')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})


class SectionOurCertificateForm(forms.ModelForm):

    class Meta:
        model = SectionOurCertificate
        fields = ('title',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})


class SectionPartnerExperienceForm(forms.ModelForm):

    class Meta:
        model = SectionPartnerExperience
        fields = ('title',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})


class SectionClientSayForm(forms.ModelForm):

    class Meta:
        model = SectionClientSay
        fields = ('title',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})


class SectionBlogForm(forms.ModelForm):

    class Meta:
        model = SectionBlog
        fields = ('title',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})


class SectionWhyDatasamudraForm(forms.ModelForm):

    class Meta:
        model = SectionWhyDatasamudra
        fields = ('title', 'subtitle', 'title_1', 'subtitle_1', 'icon_1', 'title_2', 'subtitle_2', 'icon_2', 'title_3', 'subtitle_3', 'icon_3', 'file')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle'].widget.attrs.update({'class': 'form-control'})

        self.fields['title_1'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle_1'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon_1'].widget.attrs.update({'class': 'form-control'})

        self.fields['title_2'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle_2'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon_2'].widget.attrs.update({'class': 'form-control'})

        self.fields['title_3'].widget.attrs.update({'class': 'form-control'})
        self.fields['subtitle_3'].widget.attrs.update({'class': 'form-control'})
        self.fields['icon_3'].widget.attrs.update({'class': 'form-control'})

        self.fields['file'].widget.attrs.update({'class': 'form-control', 'accept': 'video/*/*'})



class AboutCareerForm(forms.ModelForm):    
    class Meta:
        model = AboutCareer
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})

class AboutOfferForm(forms.ModelForm):    
    class Meta:
        model = AboutOffer
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class AboutPaymentForm(forms.ModelForm):    
    class Meta:
        model = AboutPayment
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class AboutFaqForm(forms.ModelForm):    
    class Meta:
        model = AboutFaq
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})



class AboutContactUsForm(forms.ModelForm):    
    class Meta:
        model = AboutContactUs
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})



class AboutBrochureForm(forms.ModelForm):    
    class Meta:
        model = AboutBrochure
        fields = ('title', 'content', 'breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].required = True
        self.fields['breadcrumb_title'].required = True
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['content'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class AboutPartnerForm(forms.ModelForm):    
    class Meta:
        model = AboutPartner
        fields = ('title', 'content', 'breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].required = True
        self.fields['breadcrumb_title'].required = True
        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['content'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})

class AboutGalleryForm(forms.ModelForm):    
    class Meta:
        model = AboutGallery
        fields = ('breadcrumb_title', 'breadcrumb_desc')


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['breadcrumb_title'].required = True
        self.fields['breadcrumb_title'].widget.attrs.update({'class': 'form-control'})
        self.fields['breadcrumb_desc'].widget.attrs.update({'class': 'form-control'})


class AboutDatasamudraForm(forms.ModelForm):    
    class Meta:
        model = AboutDatasamudra
        fields = ('content',)


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['content'].required = True
        self.fields['content'].widget.attrs.update({'class': 'form-control'})



class SeoMetaDataForm(forms.ModelForm):

    class Meta:
        model = SeoMetaData
        fields = ('file',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Add HTML accept attribute to allow only JSON files in the file input
        self.fields['file'].widget.attrs.update({'class': 'form-control', 'accept': '.json/*'})

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            if not file.name.endswith('.json'):
                raise ValidationError("Only JSON files are allowed.")
        return file


class MultipleImageInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.ImageField):
    widget = MultipleImageInput

    def clean(self, data, initial=None):
        if not data:
            return []
        if isinstance(data, (list, tuple)):
            return [
                super(MultipleImageField, self).clean(image, initial)
                for image in data
                if image
            ]
        return [super(MultipleImageField, self).clean(data, initial)]


class EventForm(forms.ModelForm):
    images = MultipleImageField(
        required=False,
        label='Event images',
    )
    banner_image = forms.CharField(
        required=False,
        widget=forms.HiddenInput(),
    )

    class Meta:
        model = Event
        fields = (
            'title',
            'event_type',
            'category',
            'badge',
            'date',
            'time_label',
            'location',
            'audience',
            'summary',
            'highlights',
            'description',
            'is_featured',
        )
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 3}),
            'highlights': forms.Textarea(attrs={'rows': 4}),
            'description': CKEditorWidget(),
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['title'].widget.attrs.update({'class': 'form-control'})
        self.fields['event_type'].widget.attrs.update({'class': 'form-select'})
        self.fields['category'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. Industry & Technology'})
        self.fields['badge'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. Technical Summit'})
        self.fields['date'].widget.attrs.update({'class': 'form-control'})
        self.fields['time_label'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. 10:00 AM - 01:30 PM IST'})
        self.fields['location'].widget.attrs.update({'class': 'form-control'})
        self.fields['audience'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. ISPs, OEM Partners & Cloud Teams'})
        self.fields['summary'].widget.attrs.update({'class': 'form-control', 'rows': 3})
        self.fields['highlights'].widget.attrs.update({
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Field lessons from Delhi-NCR, Chennai and Pune rollouts\nDCN redundancy and protection switching best practices',
        })
        self.fields['description'].widget.attrs.update({'class': 'form-control', 'rows': 4})
        self.fields['is_featured'].widget.attrs.update({'class': 'form-check-input'})
        self.fields['images'].widget.attrs.update({
            'class': 'form-control',
            'accept': 'image/*',
            'multiple': True,
        })
        if self.instance.pk and self.instance.featured_image:
            banner_image = self.instance.images.filter(
                image=self.instance.featured_image.name,
            ).first()
            self.initial['banner_image'] = (
                f'gallery:{banner_image.pk}' if banner_image else 'featured'
            )

    def clean_banner_image(self):
        banner_image = self.cleaned_data['banner_image']
        if not banner_image:
            return ''

        if banner_image == 'featured':
            if not self.instance.pk or not self.instance.featured_image:
                raise ValidationError('Select a valid banner image.')
            if self.data.get('delete-featured-image') == '1':
                raise ValidationError('A photo marked for deletion cannot be the banner.')
            return banner_image

        kind, separator, value = banner_image.partition(':')
        if not separator:
            raise ValidationError('Select a valid banner image.')

        if kind == 'gallery':
            try:
                image_id = int(value)
            except ValueError:
                raise ValidationError('Select a valid banner image.') from None
            if not self.instance.pk or not self.instance.images.filter(pk=image_id).exists():
                raise ValidationError('Select an image belonging to this event.')
            return banner_image

        if kind == 'upload':
            try:
                image_index = int(value)
            except ValueError:
                raise ValidationError('Select a valid banner image.') from None
            if image_index < 0 or image_index >= len(self.cleaned_data.get('images', [])):
                raise ValidationError('Select one of the uploaded images as the banner.')
            return banner_image

        raise ValidationError('Select a valid banner image.')

    def clean(self):
        cleaned_data = super().clean()
        deleted_images = (
            self.data.getlist('delete-image')
            if hasattr(self.data, 'getlist')
            else [self.data['delete-image']] if self.data.get('delete-image') else []
        )
        try:
            deleted_ids = {int(image_id) for image_id in deleted_images}
        except ValueError:
            self.add_error(None, 'One or more selected images are invalid.')
            return cleaned_data

        if deleted_ids:
            existing_ids = (
                set(self.instance.images.filter(pk__in=deleted_ids).values_list('pk', flat=True))
                if self.instance.pk
                else set()
            )
            if deleted_ids != existing_ids:
                self.add_error(None, 'One or more selected images do not belong to this event.')

        cleaned_data['deleted_image_ids'] = deleted_ids
        banner_image = cleaned_data.get('banner_image', '')
        if banner_image.startswith('gallery:'):
            try:
                banner_id = int(banner_image.partition(':')[2])
            except ValueError:
                banner_id = None
            if banner_id in deleted_ids:
                self.add_error('banner_image', 'A photo marked for deletion cannot be the banner.')
        elif banner_image == 'featured' and self.instance.pk and self.instance.featured_image:
            if self.instance.images.filter(
                pk__in=deleted_ids,
                image=self.instance.featured_image.name,
            ).exists():
                self.add_error('banner_image', 'A photo marked for deletion cannot be the banner.')

        return cleaned_data



class EventAgendaItemForm(forms.ModelForm):
    class Meta:
        model = EventAgendaItem
        fields = ('time', 'topic', 'speaker', 'order')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['time'].widget.attrs.update({'class': 'form-control', 'placeholder': 'e.g. 10:00 AM'})
        self.fields['topic'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Session topic'})
        self.fields['speaker'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Speaker / Practice'})
        self.fields['order'].widget.attrs.update({'class': 'form-control', 'min': 0})


class EventSpeakerForm(forms.ModelForm):
    class Meta:
        model = EventSpeaker
        fields = ('name', 'role', 'order')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['name'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Speaker or team name'})
        self.fields['role'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Role / organization'})
        self.fields['order'].widget.attrs.update({'class': 'form-control', 'min': 0})


EventAgendaItemFormSet = inlineformset_factory(
    Event,
    EventAgendaItem,
    form=EventAgendaItemForm,
    extra=0,
    can_delete=True,
)

EventSpeakerFormSet = inlineformset_factory(
    Event,
    EventSpeaker,
    form=EventSpeakerForm,
    extra=0,
    can_delete=True,
)
