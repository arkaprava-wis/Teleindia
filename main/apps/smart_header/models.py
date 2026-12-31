import os
from django.db import models
from django.contrib.auth import get_user_model
from django.urls import reverse_lazy
from django.utils.text import slugify
from django.conf import settings


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        get_user_model(), on_delete=models.CASCADE, 
        null=True, blank=True, 
        related_name='%(app_label)s_%(class)s_created_by'
    )
    updated_by = models.ForeignKey(
        get_user_model(), on_delete=models.CASCADE, 
        null=True, blank=True, 
        related_name='%(app_label)s_%(class)s_updated_by'
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ['-created_at']


class TopHeader(BaseModel):
    title = models.CharField(max_length=255)
    url = models.CharField(max_length=255, default='javascript:;')
    order = models.PositiveIntegerField(default=0, help_text="Determines the order")

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Top Header'
        verbose_name_plural = 'Top Headers'
        ordering = ["order"]

    @property
    def update_url(self):
        return reverse_lazy('top_header_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('top_header_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('top_header_status', kwargs={'pk': self.pk})



class Certificate(BaseModel):    
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='certificates/')
    
    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Certificate'
        verbose_name_plural = 'Certificates'

    @property
    def update_url(self):
        return reverse_lazy('certificate_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('certificate_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('certificate_status', kwargs={'pk': self.pk})


class Partner(BaseModel):    
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='partners/')
    
    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Partner'
        verbose_name_plural = 'Partners'

    @property
    def update_url(self):
        return reverse_lazy('partner_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('partner_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('partner_status', kwargs={'pk': self.pk})


class Testimonial(BaseModel):    
    client_name = models.CharField(max_length=255, verbose_name='Client Name')
    client_position = models.CharField(max_length=255, verbose_name='Client Position')
    client_avatar = models.ImageField(upload_to='client_avatars/', null=True, blank=True, verbose_name='Client Picture')
    quote = models.TextField(verbose_name='Client Quote')
    
    def __str__(self):
        return self.client_name

    class Meta(BaseModel.Meta):
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'

    @property
    def detail_url(self):
        return None

    @property
    def update_url(self):
        return reverse_lazy('testimonial_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('testimonial_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('testimonial_status', kwargs={'pk': self.pk})


class Header(BaseModel):
    title = models.CharField(max_length=255)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        related_name='children', 
        blank=True, 
        null=True
    )
    link = models.CharField(max_length=255, blank=True, null=True,)
    description = models.CharField(max_length=255, blank=True)
    menu_key = models.SlugField(max_length=100, unique=True, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_animated = models.BooleanField(default=False, verbose_name='CTA / Button')

    def save(self, *args, **kwargs):
        if not self.menu_key:
            base_key = slugify(self.title) or f'header-{Header.objects.count() + 1}'
            menu_key = base_key
            suffix = 2
            while Header.objects.filter(menu_key=menu_key).exclude(pk=self.pk).exists():
                menu_key = f'{base_key}-{suffix}'
                suffix += 1
            self.menu_key = menu_key
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title if not self.parent else f'{self.parent.title} => {self.title}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Header'
        verbose_name_plural = 'Headers'
        ordering = ['parent__id', 'order', 'id']
        get_latest_by = 'id'
        unique_together = ('parent', 'link')

    @property
    def update_url(self):
        return reverse_lazy('header_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('header_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('header_status', kwargs={'pk': self.pk})


class Footer(BaseModel):
    title = models.CharField(max_length=255)
    parent = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        related_name='children', 
        blank=True, 
        null=True
    )
    link = models.CharField(max_length=255, blank=True, null=True)
    section_key = models.CharField(
        max_length=20,
        choices=(('navigate', 'Navigate'), ('services', 'Services')),
        blank=True,
        null=True,
    )
    menu_key = models.CharField(max_length=100, blank=True, null=True, unique=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title if not self.parent else f'{self.parent.title} => {self.title}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Footer'
        verbose_name_plural = 'Footers'
        ordering = ['parent__id', 'order', 'id']
        get_latest_by = 'id'
        unique_together = ('parent', 'link')

    @property
    def update_url(self):
        return reverse_lazy('footer_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('footer_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('footer_status', kwargs={'pk': self.pk})


class FooterOfficeLocation(BaseModel):
    region = models.CharField(max_length=100)
    office_type = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    address = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=50)
    link = models.URLField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f'{self.region} - {self.office_type}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Footer Office Location'
        verbose_name_plural = 'Footer Office Locations'
        ordering = ('order', 'id')


class HomepageSettings(BaseModel):
    page_name = models.CharField(max_length=255, default='Home')
    page_title = models.CharField(max_length=255)
    meta_title = models.CharField(max_length=255, blank=True, null=True)
    meta_description = models.TextField(blank=True, null=True)
    og_image = models.ImageField(upload_to='homepage/', blank=True, null=True)
    canonical_url = models.URLField(blank=True, null=True)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.page_name

    class Meta(BaseModel.Meta):
        verbose_name = 'Homepage Setting'
        verbose_name_plural = 'Homepage Settings'


class HomepageSection(BaseModel):
    class Section(models.TextChoices):
        HERO = 'hero', 'Banners'
        CORE_CAPABILITIES = 'core_capabilities', 'Core Capabilities'
        SERVICES = 'services', 'Solutions & Services'
        COMPANY_PROFILE = 'company_profile', 'Company Profile'
        TIMELINE = 'timeline', 'Company Timeline'
        WHY_CHOOSE_US = 'why_choose_us', 'Why Choose Us'
        VISION_MISSION = 'vision_mission', 'Vision & Mission'
        INDUSTRIES = 'industries', 'Industries'
        FEATURED_PROJECTS = 'featured_projects', 'Featured Projects'
        CLIENTS = 'clients', 'Clients / Partners'
        INSIGHTS = 'insights', 'News & Insights'
        CONTACT_CTA = 'contact_cta', 'Contact CTA'

    section_key = models.CharField(max_length=40, choices=Section.choices, unique=True)
    eyebrow = models.CharField(max_length=255, blank=True, null=True)
    heading = models.CharField(max_length=255)
    subheading = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    supporting_text = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='homepage/sections/', blank=True, null=True)
    image_alt = models.CharField(max_length=255, blank=True, null=True)
    primary_cta_text = models.CharField(max_length=100, blank=True, null=True)
    primary_cta_url = models.CharField(max_length=255, blank=True, null=True)
    secondary_cta_text = models.CharField(max_length=100, blank=True, null=True)
    secondary_cta_url = models.CharField(max_length=255, blank=True, null=True)
    vision_heading = models.CharField(max_length=255, blank=True, null=True)
    vision_description = models.TextField(blank=True, null=True)
    mission_heading = models.CharField(max_length=255, blank=True, null=True)
    mission_description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.get_section_key_display()

    class Meta(BaseModel.Meta):
        verbose_name = 'Homepage Section'
        verbose_name_plural = 'Homepage Sections'


class HomepageItem(BaseModel):
    section = models.ForeignKey(HomepageSection, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='homepage/items/', blank=True, null=True)
    icon = models.CharField(max_length=100, blank=True, null=True)
    url = models.CharField(max_length=255, blank=True, null=True)
    date_label = models.CharField(max_length=100, blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        ordering = ('order', 'id')
        verbose_name = 'Homepage Item'
        verbose_name_plural = 'Homepage Items'



class DataCenterService(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    url = models.CharField(max_length=255, default='#')
    icon = models.FileField(upload_to='data-center-services/icons/', null=True, blank=True, help_text='accept only video file mp4 format')
    order = models.PositiveIntegerField(default=0, help_text="Determines the order")

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Data Center Service'
        verbose_name_plural = 'Data Center Services'
        ordering = ('order',)

    @property
    def update_url(self):
        return reverse_lazy('data_center_service_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('data_center_service_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('data_center_service_status', kwargs={'pk': self.pk})


class Facility(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='facilities/', null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Facility'
        verbose_name_plural = 'Facilities'

    @property
    def update_url(self):
        return reverse_lazy('facility_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('facility_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('facility_status', kwargs={'pk': self.pk})


class ExclusiveOffer(BaseModel):
    title = models.CharField(max_length=255)
    icon = models.CharField(max_length=50, default='gift')
    description = models.TextField()
    button_text = models.CharField(max_length=100)
    button_link = models.URLField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Exclusive Offer'
        verbose_name_plural = 'Exclusive Offers'

    @property
    def update_url(self):
        return reverse_lazy('exclusive_offer_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('exclusive_offer_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('exclusive_offer_status', kwargs={'pk': self.pk})



class CompanyProfile(BaseModel):
    title = models.CharField(max_length=255)
    icon = models.CharField(max_length=50, default='bullseye')
    description = models.TextField()

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Company Profile'
        verbose_name_plural = 'Company Profiles'

    @property
    def update_url(self):
        return reverse_lazy('company_profile_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('company_profile_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('company_profile_status', kwargs={'pk': self.pk})



class WhyDatasamudra(BaseModel):
    title = models.CharField(max_length=255)
    icon = models.CharField(max_length=50, default='check-circle')
    description = models.TextField()

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Why Datasamudra'
        verbose_name_plural = 'Why Datasamudra'

    @property
    def update_url(self):
        return reverse_lazy('why_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('why_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('why_us_status', kwargs={'pk': self.pk})


class ContactUs(BaseModel):
    phone_number = models.CharField(max_length=50)
    email_address = models.EmailField(max_length=255)
    global_presence = models.CharField(
        max_length=255,
        default='India · Singapore · UAE'
    )
    address = models.CharField(max_length=255)
    website_address = models.URLField(null=True, blank=True)
    is_footer = models.BooleanField(default=False)
    twitter_url = models.URLField(null=True, blank=True)
    facebook_url = models.URLField(null=True, blank=True)
    linkedin_url = models.URLField(null=True, blank=True)
    instagram_url = models.URLField(null=True, blank=True)

    def __str__(self):
        return f'{self.phone_number} - {self.email_address}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Contact Us'
        verbose_name_plural = 'Contact Us'

    @property
    def update_url(self):
        return reverse_lazy('contact_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('contact_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('contact_us_status', kwargs={'pk': self.pk})


class Faq(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Faq'
        verbose_name_plural = 'Faqs'

    
    @property
    def update_url(self):
        return reverse_lazy('faq_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('faq_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('faq_status', kwargs={'pk': self.pk})


class DataCenter(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    slug = models.CharField(max_length=255, unique=True, editable=False)
    title = models.CharField(max_length=255,)
    description = models.TextField()
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    def __str__(self):
        return self.name

    class Meta(BaseModel.Meta):
        verbose_name = 'Data Center'
        verbose_name_plural = 'Data Centers'

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        return super().save(*args, **kwargs)
    
    @property
    def facilities(self):
        return self.all_facilities.filter(is_active=True)
    
    def get_absolute_url(self):
        return reverse_lazy('data_center', kwargs={'slug': self.slug})
    
    @property
    def detail_url(self):
        return self.get_absolute_url()
    
    @property
    def update_url(self):
        return reverse_lazy('data_center_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('data_center_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('data_center_status', kwargs={'pk': self.pk})


class DataCenterFacility(BaseModel):
    data_center = models.ForeignKey(DataCenter, on_delete=models.CASCADE, related_name='all_facilities')
    title = models.CharField(max_length=255)
    icon = models.CharField(max_length=50, default='bolt')
    description = models.TextField()

    def __str__(self):
        return f'{self.data_center} - {self.title}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Data Center Facility'
        verbose_name_plural = 'Data Center Facilities'

    @property
    def update_url(self):
        return reverse_lazy('data_center_facility_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('data_center_facility_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('data_center_facility_status', kwargs={'pk': self.pk})


class WorkWithUs(BaseModel):
    title = models.CharField(max_length=255)
    icon = models.CharField(max_length=50, default='lightbulb')
    description = models.TextField()

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Work With Us'
        verbose_name_plural = 'Work With Us'

    @property
    def update_url(self):
        return reverse_lazy('work_with_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('work_with_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('work_with_us_status', kwargs={'pk': self.pk})


class Service(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True, editable=False)
    banner = models.ImageField(upload_to='services/', null=True, blank=True)
    title = models.CharField(max_length=255)
    short_desc = models.TextField(blank=True, verbose_name='Homepage Card Summary')
    icon = models.CharField(max_length=50, blank=True, default='cpu')
    order = models.PositiveIntegerField(default=0, help_text='Determines display order on homepage')
    description = models.TextField()
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        return super().save(*args, **kwargs)

    class Meta(BaseModel.Meta):
        verbose_name = 'Service'
        verbose_name_plural = 'Services'
        ordering = ('order', 'id')

    @property
    def features(self):
        return self.service_feature.filter(is_active=True)
    

    def get_absolute_url(self):
        return reverse_lazy('service', kwargs={'slug': self.slug})
    
    @property
    def detail_url(self):
        return self.get_absolute_url()

    @property
    def update_url(self):
        return reverse_lazy('service_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('service_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('service_status', kwargs={'pk': self.pk})


class ServiceFeature(BaseModel):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='service_feature')
    title = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(max_length=255, unique=True, editable=False)
    description = models.TextField()

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        return super().save(*args, **kwargs)

    class Meta(BaseModel.Meta):
        verbose_name = 'Service Feature'
        verbose_name_plural = 'Service Features'

    @property
    def update_url(self):
        return reverse_lazy('service_feature_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('service_feature_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('service_feature_status', kwargs={'pk': self.pk})


class CallToAction(BaseModel):
    title = models.CharField(max_length=255, verbose_name='Title')
    description = models.TextField(verbose_name='Description')
    nav_text = models.CharField(max_length=255, verbose_name='Nav Text')
    nav_link = models.CharField(max_length=255, default='javascript:;', verbose_name='Nav Link',)
    image = models.ImageField(upload_to='section-exclusive-offer/', null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta(BaseModel.Meta):
        verbose_name = 'Call To Action'
        verbose_name_plural = 'Call To Actions'

    @property
    def update_url(self):
        return reverse_lazy('call_to_action_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('call_to_action_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('call_to_action_status', kwargs={'pk': self.pk})


class Banner(BaseModel):
    class Category(models.TextChoices):
        VIDEO = 'video', 'Video'
        IMAGE = 'image', 'Image'
        FEATURE = 'feature', 'Feature'

    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    content = models.TextField(blank=True, null=True)
    features = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="banners/", blank=True, null=True)
    video = models.FileField(upload_to="banners/videos/", blank=True, null=True)
    type = models.CharField(max_length=10, choices=Category.choices, default=Category.IMAGE)
    button1_text = models.CharField(max_length=100, blank=True, null=True)
    button1_url = models.CharField(max_length=255, blank=True, null=True)
    button2_text = models.CharField(max_length=100, blank=True, null=True)
    button2_url = models.CharField(max_length=255, blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Determines the slide order")

    class Meta(BaseModel.Meta):
        ordering = ["order"]
        verbose_name = "Banner"
        verbose_name_plural = "Banners"

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('banner_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('banner_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('banner_status', kwargs={'pk': self.pk})
    

class OurTeam(BaseModel):
    name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    image = models.ImageField(upload_to="our-teams/", blank=True, null=True)

    class Meta(BaseModel.Meta):
        ordering = ["name"]
        verbose_name = "Our Team"
        verbose_name_plural = "Our Teams"

    def __str__(self):
        return self.name

    @property
    def update_url(self):
        return reverse_lazy('our_team_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('our_team_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('our_team_status', kwargs={'pk': self.pk})


class AboutUs(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to="about-us/")
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Us'
        verbose_name_plural = 'About Us'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('about_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_us_status', kwargs={'pk': self.pk})


class AboutGNOC(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to="about-gnoc/")
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About GNOC'
        verbose_name_plural = 'About GNOC'

    def __str__(self):
        return self.title

    @property
    def update_url(self):
        return reverse_lazy('about_gnoc_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_gnoc_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_gnoc_status', kwargs={'pk': self.pk})


class GNOCFeature(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    icon = models.CharField(max_length=20, default='server')

    class Meta(BaseModel.Meta):
        verbose_name = 'GNOC Feature'
        verbose_name_plural = 'GNOC Feature'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('gnoc_feature_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('gnoc_feature_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('gnoc_feature_status', kwargs={'pk': self.pk})


class AboutUsContent(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    icon = models.CharField(max_length=20, default='bullseye')
    is_full = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        verbose_name = 'About Us Content'
        verbose_name_plural = 'About Us Content'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('about_us_feature_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_us_feature_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_us_feature_status', kwargs={'pk': self.pk})


class Offer(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    icon = models.CharField(max_length=20, default='tags')
    code = models.CharField(max_length=20, unique=True)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0.0)
    image = models.ImageField(upload_to='offers/', null=True, blank=True)
    service = models.ForeignKey(Service, on_delete=models.CASCADE, null=True, blank=True)
    is_popup = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        verbose_name = 'Offer'
        verbose_name_plural = 'Offers'

    def __str__(self):
        return self.code
    
    @property
    def update_url(self):
        return reverse_lazy('offer_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('offer_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('offer_status', kwargs={'pk': self.pk})


class Enquiry(BaseModel):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.IntegerField()
    message = models.TextField(max_length=500, null=True, blank=True)
    partner_enquiry = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        verbose_name = 'Enquiry'
        verbose_name_plural = 'Enquiries'

    def __str__(self):
        return self.name


class Gallery(BaseModel):
    image = models.ImageField(upload_to='galleries/')

    class Meta(BaseModel.Meta):
        verbose_name = 'Gallery'
        verbose_name_plural = 'Galleries'

    def __str__(self):
        return self.image.url
    

    @property
    def update_url(self):
        return reverse_lazy('gallery_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('gallery_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('gallery_status', kwargs={'pk': self.pk})


class AboutCareer(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Career'
        verbose_name_plural = 'About Career'

    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_career_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_career_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_career_status', kwargs={'pk': self.pk})


class Job(BaseModel):
    title = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    experience = models.CharField(max_length=5, help_text='in years')
    content = models.TextField()
    is_closed = models.BooleanField(default=False)

    class Meta(BaseModel.Meta):
        verbose_name = 'Job'
        verbose_name_plural = 'Jobs'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('job_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('job_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('job_status', kwargs={'pk': self.pk})

    @property
    def position_url(self):
        return reverse_lazy('job_position', kwargs={'pk': self.pk})


class JobInterestArea(BaseModel):
    name = models.CharField(max_length=255, unique=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Job Interest Area'
        verbose_name_plural = 'Job Interest Areas'

    def __str__(self):
        return self.name
    
    @property
    def update_url(self):
        return reverse_lazy('job_area_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('job_area_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('job_area_status', kwargs={'pk': self.pk})


class JobApplication(BaseModel):
    full_name = models.CharField(max_length=255, verbose_name='Full Name')
    email_address = models.EmailField(max_length=155, verbose_name='Email Address')
    phone_number = models.IntegerField(verbose_name='Phone Number')
    resume = models.FileField(upload_to='job-application/resumes/', verbose_name='Upload Resume', help_text='accept only .pdf file')
    interest_area = models.ForeignKey(JobInterestArea, on_delete=models.CASCADE, verbose_name='Select Area of Interest')
    job = models.ForeignKey(Job, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Job Application'
        verbose_name_plural = 'Job Applications'

    def __str__(self):
        return f'Job Application: {self.pk}'


class Brochure(BaseModel):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    file = models.FileField(upload_to="brochure/", help_text='accept only .pdf file', null=True, blank=True)
    link = models.URLField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Brochure'
        verbose_name_plural = 'Brochures'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('brochure_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('brochure_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('brochure_status', kwargs={'pk': self.pk})


class PrivacyPolicy(BaseModel):
    content = models.TextField()
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'Privacy Policy'
        verbose_name_plural = 'Privacy Policy'

    def __str__(self):
        return self.content
    
    @property
    def detail_url(self):
        return reverse_lazy('privacy_and_policy')
    
    @property
    def update_url(self):
        return reverse_lazy('privacy_policy_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('privacy_policy_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('privacy_policy_status', kwargs={'pk': self.pk})


class TermsAndCondition(BaseModel):
    content = models.TextField()
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'Terms and Condition'
        verbose_name_plural = 'Terms and Conditions'

    def __str__(self):
        return self.content
    
    @property
    def detail_url(self):
        return reverse_lazy('terms_and_condition')
    
    @property
    def update_url(self):
        return reverse_lazy('terms_and_condition_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('terms_and_condition_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('terms_and_condition_status', kwargs={'pk': self.pk})


class BlogCategory(BaseModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, editable=False)

    def __str__(self):
        return self.name

    class Meta(BaseModel.Meta):
        verbose_name = 'Blog Category'
        verbose_name_plural = 'Blog Categories'

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def update_url(self):
        return reverse_lazy('blog_category_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('blog_category_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('blog_category_status', kwargs={'pk': self.pk})


class Blog(BaseModel):
    title = models.CharField(verbose_name='Blog Title', max_length=255)
    slug = models.SlugField(verbose_name='Blog Slug', max_length=255, unique=True, editable=False)
    author = models.CharField(verbose_name='Blog Author', max_length=255)
    category = models.ForeignKey(BlogCategory, on_delete=models.CASCADE, related_name="blogs", verbose_name='Select Category', )
    content = models.TextField(verbose_name='Blog Content',)
    short_content = models.TextField(verbose_name='Blog Short Content')
    image = models.ImageField(verbose_name='BLog Image', upload_to="blog_images/")

    def __str__(self):
        return self.title
    
    class Meta(BaseModel.Meta):
        verbose_name = 'Blog'
        verbose_name_plural = 'Blogs'
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse_lazy('blog_detail', kwargs={'slug': self.slug})

    @property
    def detail_url(self):
        return self.get_absolute_url()

    @property
    def update_url(self):
        return reverse_lazy('blog_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('blog_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('blog_status', kwargs={'pk': self.pk})


# Sections
class SectionDataCenterService(BaseModel):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Data Center Service'
        verbose_name_plural = 'Section Data Center Service'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_data_center_service_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_data_center_service_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_data_center_service_status', kwargs={'pk': self.pk})



class SectionCompanyProfile(BaseModel):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255)
    image = models.ImageField(upload_to='section-company-profile/', null=True, blank=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Company Profile'
        verbose_name_plural = 'Section Company Profile'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_company_profile_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_company_profile_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_company_profile_status', kwargs={'pk': self.pk})




class SectionWhyDatasamudra(BaseModel):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255)
    
    title_1 = models.CharField(max_length=255)
    subtitle_1 = models.CharField(max_length=255)
    icon_1 = models.CharField(max_length=20)
    
    title_2 = models.CharField(max_length=255)
    subtitle_2 = models.CharField(max_length=255)
    icon_2 = models.CharField(max_length=20)
    
    title_3 = models.CharField(max_length=255)
    subtitle_3 = models.CharField(max_length=255)
    icon_3 = models.CharField(max_length=20)

    file = models.FileField(upload_to='section-why-datasamudra/')

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Why Datasamudra'
        verbose_name_plural = 'Section Why Datasamudra'

    def __str__(self):
        return self.title_1
    
    @property
    def update_url(self):
        return reverse_lazy('section_why_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_why_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_why_us_status', kwargs={'pk': self.pk})


    

class SectionExclusiveOffer(BaseModel):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255)
    image = models.ImageField(upload_to='section-exclusive-offer/', null=True, blank=True)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Exclusive Offer'
        verbose_name_plural = 'Section Exclusive Offer'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_exclusive_offer_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_exclusive_offer_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_exclusive_offer_status', kwargs={'pk': self.pk})


class SectionDatasamudraFacility(BaseModel):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Datasamudra Facility'
        verbose_name_plural = 'Section Datasamudra Facility'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_datasamudra_facility_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_datasamudra_facility_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_datasamudra_facility_status', kwargs={'pk': self.pk})


class SectionOurCertificate(BaseModel):
    title = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Our Certificate'
        verbose_name_plural = 'Section Our Certificate'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_our_certificate_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_our_certificate_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_our_certificate_status', kwargs={'pk': self.pk})


class SectionPartnerExperience(BaseModel):
    title = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Partner Experience'
        verbose_name_plural = 'Section Partner Experience'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_partner_experience_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_partner_experience_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_partner_experience_status', kwargs={'pk': self.pk})


class SectionClientSay(BaseModel):
    title = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Client Say'
        verbose_name_plural = 'Section Client Say'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_client_say_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_client_say_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_client_say_status', kwargs={'pk': self.pk})

    
class SectionBlog(BaseModel):
    title = models.CharField(max_length=255)

    class Meta(BaseModel.Meta):
        verbose_name = 'Section Blog'
        verbose_name_plural = 'Section Blog'

    def __str__(self):
        return self.title
    
    @property
    def update_url(self):
        return reverse_lazy('section_blog_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('section_blog_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('section_blog_status', kwargs={'pk': self.pk})


def seo_metadata_upload_path(instance, filename):
    """Ensure every uploaded file is saved as 'seo/meta_data.json'."""
    return 'seo/meta_data.json'

class SeoMetaData(BaseModel):
    file = models.FileField(upload_to=seo_metadata_upload_path, help_text='Only JSON files are allowed.')

    class Meta(BaseModel.Meta):
        verbose_name = 'SEO Meta Data'
        verbose_name_plural = 'SEO Meta Data'

    def __str__(self):
        return self.file.name
    
    def save(self, *args, **kwargs):
        """Only delete the existing file if a new file is being uploaded."""
        if self.pk:  # Check if this instance already exists in the database
            existing = SeoMetaData.objects.filter(pk=self.pk).first()
            if existing and self.file and existing.file != self.file:
                file_path = os.path.join(settings.MEDIA_ROOT, 'seo/meta_data.json')

                # Delete the existing file only if a new file is provided
                if os.path.exists(file_path):
                    os.remove(file_path)

        super().save(*args, **kwargs)


    @property
    def update_url(self):
        return reverse_lazy('seo_meta_data_update', kwargs={'pk': self.pk})
    

class ChatWithUs(BaseModel):
    number = models.CharField(max_length=50, verbose_name='Whatsapp Number')

    def __str__(self):
        return f'{self.number}'

    class Meta(BaseModel.Meta):
        verbose_name = 'Chat With Us'
        verbose_name_plural = 'Chat With Us'

    @property
    def update_url(self):
        return reverse_lazy('chat_with_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('chat_with_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('chat_with_us_status', kwargs={'pk': self.pk})


class AboutOffer(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Offer'
        verbose_name_plural = 'About Offer'

    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_offer_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_offer_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_offer_status', kwargs={'pk': self.pk})


class AboutPayment(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Payment'
        verbose_name_plural = 'About Payment'

    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_payment_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_payment_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_payment_status', kwargs={'pk': self.pk})


class AboutFaq(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Faq'
        verbose_name_plural = 'About Faq'

    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_faq_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_faq_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_faq_status', kwargs={'pk': self.pk})


class AboutContactUs(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Contact Us'
        verbose_name_plural = 'About Contact Us'

    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_contact_us_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_contact_us_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_contact_us_status', kwargs={'pk': self.pk})


class AboutBrochure(BaseModel):
    title = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Title',
    )
    content = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Content',
    )
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Brochure'
        verbose_name_plural = 'About Brochure'

    def __str__(self):
        return self.title

    @property
    def update_url(self):
        return reverse_lazy('about_brochure_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_brochure_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_brochure_status', kwargs={'pk': self.pk})


class AboutPartner(BaseModel):
    title = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Title',
    )
    content = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Content',
    )
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Partner'
        verbose_name_plural = 'About Partner'

    def __str__(self):
        return self.title

    @property
    def update_url(self):
        return reverse_lazy('about_partner_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_partner_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_partner_status', kwargs={'pk': self.pk})


class AboutGallery(BaseModel):
    # For Breadcrumb
    breadcrumb_title = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Title',
    )
    breadcrumb_desc = models.CharField(
        max_length=155,
        null=True, blank=True,
        verbose_name='Breadcrumb Description',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Event Gallery'
        verbose_name_plural = 'About Event Gallery'


    def __str__(self):
        return self.breadcrumb_title

    @property
    def update_url(self):
        return reverse_lazy('about_gallery_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_gallery_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_gallery_status', kwargs={'pk': self.pk})

class AboutDatasamudra(BaseModel):
    content = models.CharField(
        max_length=255,
        null=True, blank=True,
        verbose_name='Content',
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'About Datasamudra'
        verbose_name_plural = 'About Datasamudra'

    def __str__(self):
        return self.content

    @property
    def update_url(self):
        return reverse_lazy('about_datasamudra_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('about_datasamudra_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('about_datasamudra_status', kwargs={'pk': self.pk})


class Event(BaseModel):
    class EventType(models.TextChoices):
        INTERNAL = 'internal', 'Internal'
        EXTERNAL = 'external', 'External'

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, editable=False)
    category = models.CharField(max_length=100, blank=True)
    badge = models.CharField(max_length=60, blank=True, verbose_name='Highlight Badge')
    summary = models.TextField(blank=True, verbose_name='Short Summary')
    highlights = models.TextField(
        blank=True,
        verbose_name='Session Highlights',
        help_text='Enter one highlight per line.',
    )
    description = models.TextField(null=True, blank=True)
    date = models.DateTimeField()
    time_label = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Time / Schedule',
        help_text='e.g. 10:00 AM - 01:30 PM IST',
    )
    location = models.CharField(max_length=255, blank=True)
    audience = models.CharField(max_length=255, blank=True, verbose_name='Audience Focus')
    event_type = models.CharField(
        max_length=10,
        choices=EventType.choices,
        default=EventType.EXTERNAL,
    )
    is_featured = models.BooleanField(default=False, verbose_name='Featured Event')
    featured_image = models.ImageField(
        upload_to='event-gallery/',
        null=True,
        blank=True,
    )

    class Meta(BaseModel.Meta):
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ["-date"]

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        base_slug = slugify(self.title) or 'event'
        slug = base_slug
        suffix = 2
        while Event.objects.filter(slug=slug).exclude(pk=self.pk).exists():
            slug = f'{base_slug}-{suffix}'
            suffix += 1
        self.slug = slug
        super().save(*args, **kwargs)
    
    def top_three_images(self):
        return self.images.all()[:3]

    @property
    def highlights_list(self):
        if not self.highlights:
            return []
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]
    
    @property
    def detail_url(self):
        return reverse_lazy('event_detail', kwargs={'slug': self.slug})
    
    @property
    def update_url(self):
        return reverse_lazy('event_update', kwargs={'pk': self.pk})

    @property
    def delete_url(self):
        return reverse_lazy('event_delete', kwargs={'pk': self.pk})

    @property
    def status_url(self):
        return reverse_lazy('event_status', kwargs={'pk': self.pk})
    

class EventGallery(BaseModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='event-gallery/')

    class Meta(BaseModel.Meta):
        verbose_name = 'Event Gallery'
        verbose_name_plural = 'Event Gallery'

    def __str__(self):
        return self.event.title
    
    @property
    def update_url(self):
        return reverse_lazy('event_gallery_update', kwargs={'pk': self.pk})
    
    @property
    def delete_url(self):
        return reverse_lazy('event_gallery_delete', kwargs={'pk': self.pk})


class EventAgendaItem(BaseModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='agenda_items')
    time = models.CharField(max_length=50, help_text='e.g. 10:00 AM')
    topic = models.CharField(max_length=255)
    speaker = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta(BaseModel.Meta):
        verbose_name = 'Event Agenda Item'
        verbose_name_plural = 'Event Agenda Items'
        ordering = ('order', 'id')

    def __str__(self):
        return f'{self.event.title} - {self.time}: {self.topic}'


class EventSpeaker(BaseModel):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='speakers')
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta(BaseModel.Meta):
        verbose_name = 'Event Speaker'
        verbose_name_plural = 'Event Speakers'
        ordering = ('order', 'id')

    def __str__(self):
        return f'{self.event.title} - {self.name}'
