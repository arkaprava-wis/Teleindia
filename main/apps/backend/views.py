from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.db import transaction
from django.db.models import Count
from django.core.files.storage import default_storage
from apps.core.views import BaseDetailView, BaseListView, BaseCreateView, BaseUpdateView, BaseStatusView, BaseDeleteView
from apps.smart_header.models import *
from apps.smart_header.forms import *


class EnquiryListView(BaseListView):
    template_name = 'backend/enquiries/list.html'
    model = Enquiry

    def get_queryset(self):
        partner = self.request.GET.get('partner', 'False').lower()
        queryset = super().get_queryset().filter(partner_enquiry=True if partner == 'true' else False)
        return queryset


# For the Top Header CRUD
class TopHeaderListView(BaseListView):
    template_name = 'backend/common/top-headers/list.html'
    model = TopHeader
    add_url = reverse_lazy('top_header_create')


class TopHeaderDeleteView(BaseDeleteView):
    model = TopHeader
    success_url = reverse_lazy('top_headers')


class TopHeaderStatusView(BaseStatusView):
    model = TopHeader
    success_url = reverse_lazy('top_headers')


class TopHeaderCreateView(BaseCreateView):
    template_name = 'backend/common/top-headers/add.html'
    model = TopHeader
    form_class = TopHeaderForm
    success_url = reverse_lazy('top_headers')

class TopHeaderUpdateView(BaseUpdateView):
    template_name = 'backend/common/top-headers/add.html'
    model = TopHeader
    form_class = TopHeaderForm
    success_url = reverse_lazy('top_headers')


# For the Header CRUD
class HeaderListView(BaseListView):
    template_name = 'backend/common/headers/list.html'
    model = Header
    add_url = reverse_lazy('header_create')


class HeaderDeleteView(BaseDeleteView):
    model = Header
    success_url = reverse_lazy('headers')


class HeaderStatusView(BaseStatusView):
    model = Header
    success_url = reverse_lazy('headers')


class HeaderCreateView(BaseCreateView):
    template_name = 'backend/common/headers/add.html'
    model = Header
    form_class = HeaderForm
    success_url = reverse_lazy('headers')

class HeaderUpdateView(BaseUpdateView):
    template_name = 'backend/common/headers/add.html'
    model = Header
    form_class = HeaderForm
    success_url = reverse_lazy('headers')


# For the Footer CRUD
class FooterListView(BaseListView):
    template_name = 'backend/common/footers/list.html'
    model = Footer
    add_url = reverse_lazy('footer_create')


class FooterDeleteView(BaseDeleteView):
    model = Footer
    success_url = reverse_lazy('footers')


class FooterStatusView(BaseStatusView):
    model = Footer
    success_url = reverse_lazy('footers')


class FooterCreateView(BaseCreateView):
    template_name = 'backend/common/footers/add.html'
    model = Footer
    form_class = FooterForm
    success_url = reverse_lazy('footers')

class FooterUpdateView(BaseUpdateView):
    template_name = 'backend/common/footers/add.html'
    model = Footer
    form_class = FooterForm
    success_url = reverse_lazy('footers')


class FooterOfficeLocationListView(BaseListView):
    template_name = 'backend/common/footers/offices_list.html'
    model = FooterOfficeLocation
    add_url = reverse_lazy('footer_office_create')


class FooterOfficeLocationCreateView(BaseCreateView):
    template_name = 'backend/common/footers/office_add.html'
    model = FooterOfficeLocation
    form_class = FooterOfficeLocationForm
    success_url = reverse_lazy('footer_offices')


class FooterOfficeLocationUpdateView(BaseUpdateView):
    template_name = 'backend/common/footers/office_add.html'
    model = FooterOfficeLocation
    form_class = FooterOfficeLocationForm
    success_url = reverse_lazy('footer_offices')


class FooterOfficeLocationDeleteView(BaseDeleteView):
    model = FooterOfficeLocation
    success_url = reverse_lazy('footer_offices')


class FooterOfficeLocationStatusView(BaseStatusView):
    model = FooterOfficeLocation
    success_url = reverse_lazy('footer_offices')


class HomepageSettingsListView(BaseListView):
    template_name = 'backend/common/homepage/settings_list.html'
    model = HomepageSettings
    add_url = reverse_lazy('homepage_settings_create')


class HomepageSettingsCreateView(BaseCreateView):
    template_name = 'backend/common/homepage/settings_add.html'
    model = HomepageSettings
    form_class = HomepageSettingsForm
    success_url = reverse_lazy('homepage_settings')


class HomepageSettingsUpdateView(BaseUpdateView):
    template_name = 'backend/common/homepage/settings_add.html'
    model = HomepageSettings
    form_class = HomepageSettingsForm
    success_url = reverse_lazy('homepage_settings')


class HomepageSettingsDeleteView(BaseDeleteView):
    model = HomepageSettings
    success_url = reverse_lazy('homepage_settings')


class HomepageSettingsStatusView(BaseStatusView):
    model = HomepageSettings
    success_url = reverse_lazy('homepage_settings')


class HomepageSectionListView(BaseListView):
    template_name = 'backend/common/homepage/sections_list.html'
    model = HomepageSection
    add_url = reverse_lazy('homepage_section_create')

    def get_queryset(self):
        queryset = super().get_queryset()
        section_key = self.request.GET.get('section')
        if section_key:
            queryset = queryset.filter(section_key=section_key)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section_key = self.request.GET.get('section')
        if section_key:
            context['add_url'] = reverse_lazy('homepage_section_create_for', kwargs={'section': section_key})
        else:
            context['add_url'] = reverse_lazy('homepage_section_create')
        return context


class HomepageSectionCreateView(BaseCreateView):
    template_name = 'backend/common/homepage/sections_add.html'
    model = HomepageSection
    form_class = HomepageSectionForm
    success_url = reverse_lazy('homepage_sections')

    def get_initial(self):
        initial = super().get_initial()
        section_key = self.kwargs.get('section') or self.request.GET.get('section')
        if section_key:
            initial['section_key'] = section_key
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section_key = self.kwargs.get('section') or self.request.GET.get('section')
        if section_key:
            context['title'] = f'Add {dict(HomepageSection.Section.choices).get(section_key, section_key)}'
        return context

    def get_form_class(self):
        section_key = self.kwargs.get('section') or self.request.GET.get('section')
        return {
            'services': ServicesSectionForm,
            'core_capabilities': CoreCapabilitiesSectionForm,
            'company_profile': CompanyProfileSectionForm,
            'timeline': TimelineSectionForm,
            'why_choose_us': WhyChooseUsSectionForm,
            'vision_mission': VisionMissionSectionForm,
            'industries': IndustriesSectionForm,
            'featured_projects': FeaturedProjectsSectionForm,
            'insights': InsightsSectionForm,
            'contact_cta': ContactCTASectionForm,
        }.get(section_key, HomepageSectionForm)


class HomepageSectionUpdateView(BaseUpdateView):
    template_name = 'backend/common/homepage/sections_add.html'
    model = HomepageSection
    form_class = HomepageSectionForm
    success_url = reverse_lazy('homepage_sections')

    def get_form_class(self):
        section_key = self.object.section_key if getattr(self, 'object', None) else self.get_object().section_key
        return {
            'services': ServicesSectionForm,
            'core_capabilities': CoreCapabilitiesSectionForm,
            'company_profile': CompanyProfileSectionForm,
            'timeline': TimelineSectionForm,
            'why_choose_us': WhyChooseUsSectionForm,
            'vision_mission': VisionMissionSectionForm,
            'industries': IndustriesSectionForm,
            'featured_projects': FeaturedProjectsSectionForm,
            'insights': InsightsSectionForm,
            'contact_cta': ContactCTASectionForm,
        }.get(section_key, HomepageSectionForm)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f'Edit {self.object.get_section_key_display()}'
        return context


class HomepageSectionDeleteView(BaseDeleteView):
    model = HomepageSection
    success_url = reverse_lazy('homepage_sections')


class HomepageSectionStatusView(BaseStatusView):
    model = HomepageSection
    success_url = reverse_lazy('homepage_sections')


class HomepageItemListView(BaseListView):
    template_name = 'backend/common/homepage/items_list.html'
    model = HomepageItem
    add_url = reverse_lazy('homepage_item_create')

    def get_queryset(self):
        queryset = super().get_queryset()
        section_id = self.request.GET.get('section')
        if section_id:
            queryset = queryset.filter(section_id=section_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section_id = self.request.GET.get('section')
        context['add_url'] = f"{reverse_lazy('homepage_item_create')}?section={section_id}" if section_id else reverse_lazy('homepage_item_create')
        return context


class HomepageItemCreateView(BaseCreateView):
    template_name = 'backend/common/homepage/items_add.html'
    model = HomepageItem
    form_class = HomepageItemForm
    success_url = reverse_lazy('homepage_items')

    def get_initial(self):
        initial = super().get_initial()
        section_id = self.request.GET.get('section')
        if section_id:
            initial['section'] = section_id
        return initial

    def get_success_url(self):
        section_id = self.request.POST.get('section')
        return f"{reverse_lazy('homepage_items')}?section={section_id}" if section_id else reverse_lazy('homepage_items')


class HomepageItemUpdateView(BaseUpdateView):
    template_name = 'backend/common/homepage/items_add.html'
    model = HomepageItem
    form_class = HomepageItemForm
    success_url = reverse_lazy('homepage_items')

    def get_success_url(self):
        section_id = self.request.POST.get('section')
        return f"{reverse_lazy('homepage_items')}?section={section_id}" if section_id else reverse_lazy('homepage_items')


class HomepageItemDeleteView(BaseDeleteView):
    model = HomepageItem
    success_url = reverse_lazy('homepage_items')


class HomepageItemStatusView(BaseStatusView):
    model = HomepageItem
    success_url = reverse_lazy('homepage_items')


class TimelineManageView(LoginRequiredMixin, TemplateView):
    template_name = 'backend/common/homepage/timeline_manage.html'

    def _get_section(self):
        return HomepageSection.objects.filter(
            section_key=HomepageSection.Section.TIMELINE
        ).first()

    def _get_milestones(self, section):
        if not section:
            return HomepageItem.objects.none()
        return section.items.order_by('order', 'id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section = self._get_section()
        milestones = self._get_milestones(section)
        edit_id = self.request.GET.get('edit')
        editing_milestone = None
        if section and edit_id and str(edit_id).isdigit():
            editing_milestone = section.items.filter(pk=int(edit_id)).first()

        context['title'] = 'Company Timeline'
        context['section'] = section
        context['milestones'] = milestones
        context['editing_milestone'] = editing_milestone
        context.setdefault(
            'section_form',
            TimelineSectionForm(
                instance=section,
                initial={'section_key': HomepageSection.Section.TIMELINE},
            ),
        )
        context.setdefault(
            'milestone_form',
            TimelineMilestoneForm(instance=editing_milestone),
        )
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        section = self._get_section()

        if action == 'save_section':
            required_perm = (
                'smart_header.change_homepagesection'
                if section
                else 'smart_header.add_homepagesection'
            )
            if not request.user.has_perm(required_perm):
                return self.handle_no_permission()
            form = TimelineSectionForm(request.POST, instance=section)
            if form.is_valid():
                obj = form.save(commit=False)
                obj.section_key = HomepageSection.Section.TIMELINE
                obj.save()
                messages.success(request, 'Company Timeline section header saved.')
                return redirect('timeline_manage')
            return self.render_to_response(self.get_context_data(section_form=form))

        if action == 'save_milestone':
            milestone_id = request.POST.get('milestone_id')
            editing = None
            if section and milestone_id and str(milestone_id).isdigit():
                editing = get_object_or_404(HomepageItem, pk=int(milestone_id), section=section)
            required_perm = (
                'smart_header.change_homepageitem'
                if editing
                else 'smart_header.add_homepageitem'
            )
            if not request.user.has_perm(required_perm):
                return self.handle_no_permission()
            form = TimelineMilestoneForm(request.POST, instance=editing)
            if form.is_valid():
                if not section:
                    section = HomepageSection.objects.create(
                        section_key=HomepageSection.Section.TIMELINE,
                        heading='Growing Through Expertise. Building Through Trust.',
                        is_active=True,
                    )
                item = form.save(commit=False)
                item.section = section
                item.save()
                messages.success(
                    request,
                    'Milestone updated.' if editing else 'Milestone added.',
                )
                return redirect('timeline_manage')
            return self.render_to_response(
                self.get_context_data(milestone_form=form, editing_milestone=editing)
            )

        if action == 'toggle_milestone':
            milestone_id = request.POST.get('milestone_id')
            if section and milestone_id and str(milestone_id).isdigit():
                if not request.user.has_perm('smart_header.change_homepageitem'):
                    return self.handle_no_permission()
                item = get_object_or_404(HomepageItem, pk=int(milestone_id), section=section)
                item.is_active = not item.is_active
                item.save(update_fields=['is_active'])
                messages.success(request, 'Milestone status updated.')
            return redirect('timeline_manage')

        if action == 'delete_milestone':
            milestone_id = request.POST.get('milestone_id')
            if section and milestone_id and str(milestone_id).isdigit():
                if not request.user.has_perm('smart_header.delete_homepageitem'):
                    return self.handle_no_permission()
                item = get_object_or_404(HomepageItem, pk=int(milestone_id), section=section)
                item.delete()
                messages.success(request, 'Milestone deleted.')
            return redirect('timeline_manage')

        return redirect('timeline_manage')


class IndustriesManageView(LoginRequiredMixin, TemplateView):
    template_name = 'backend/common/homepage/industries_manage.html'

    def _get_section(self):
        return HomepageSection.objects.filter(
            section_key=HomepageSection.Section.INDUSTRIES
        ).first()

    def _get_items(self, section):
        if not section:
            return HomepageItem.objects.none()
        return section.items.order_by('order', 'id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        section = self._get_section()
        items = self._get_items(section)
        edit_id = self.request.GET.get('edit')
        editing_item = None
        if section and edit_id and str(edit_id).isdigit():
            editing_item = section.items.filter(pk=int(edit_id)).first()

        context['title'] = 'Industries We Serve'
        context['section'] = section
        context['items'] = items
        context['editing_item'] = editing_item
        context.setdefault(
            'section_form',
            IndustriesSectionForm(
                instance=section,
                initial={'section_key': HomepageSection.Section.INDUSTRIES},
            ),
        )
        context.setdefault(
            'item_form',
            IndustryCardForm(instance=editing_item),
        )
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get('action')
        section = self._get_section()

        if action == 'save_section':
            required_perm = (
                'smart_header.change_homepagesection'
                if section
                else 'smart_header.add_homepagesection'
            )
            if not request.user.has_perm(required_perm):
                return self.handle_no_permission()
            form = IndustriesSectionForm(request.POST, instance=section)
            if form.is_valid():
                obj = form.save(commit=False)
                obj.section_key = HomepageSection.Section.INDUSTRIES
                obj.save()
                messages.success(request, 'Industries section header saved.')
                return redirect('industries_manage')
            return self.render_to_response(self.get_context_data(section_form=form))

        if action == 'save_item':
            item_id = request.POST.get('item_id')
            editing = None
            if section and item_id and str(item_id).isdigit():
                editing = get_object_or_404(HomepageItem, pk=int(item_id), section=section)
            required_perm = (
                'smart_header.change_homepageitem'
                if editing
                else 'smart_header.add_homepageitem'
            )
            if not request.user.has_perm(required_perm):
                return self.handle_no_permission()
            form = IndustryCardForm(request.POST, instance=editing)
            if form.is_valid():
                if not section:
                    section = HomepageSection.objects.create(
                        section_key=HomepageSection.Section.INDUSTRIES,
                        heading='Industries We Serve',
                        is_active=True,
                    )
                item = form.save(commit=False)
                item.section = section
                item.save()
                messages.success(
                    request,
                    'Industry card updated.' if editing else 'Industry card added.',
                )
                return redirect('industries_manage')
            return self.render_to_response(
                self.get_context_data(item_form=form, editing_item=editing)
            )

        if action == 'toggle_item':
            item_id = request.POST.get('item_id')
            if section and item_id and str(item_id).isdigit():
                if not request.user.has_perm('smart_header.change_homepageitem'):
                    return self.handle_no_permission()
                item = get_object_or_404(HomepageItem, pk=int(item_id), section=section)
                item.is_active = not item.is_active
                item.save(update_fields=['is_active'])
                messages.success(request, 'Industry card status updated.')
            return redirect('industries_manage')

        if action == 'delete_item':
            item_id = request.POST.get('item_id')
            if section and item_id and str(item_id).isdigit():
                if not request.user.has_perm('smart_header.delete_homepageitem'):
                    return self.handle_no_permission()
                item = get_object_or_404(HomepageItem, pk=int(item_id), section=section)
                item.delete()
                messages.success(request, 'Industry card deleted.')
            return redirect('industries_manage')

        return redirect('industries_manage')




class JobApplicationListView(BaseListView):
    template_name = 'backend/job-applications/list.html'
    model = JobApplication

    def get_queryset(self):
        queryset = super().get_queryset().select_related('job', 'interest_area')
        job_id = self.request.GET.get('job', '')
        self.selected_job = None
        self.job_filter_error = False

        if not job_id:
            return queryset
        if not job_id.isdecimal():
            self.job_filter_error = True
            return queryset.none()

        self.selected_job = Job.objects.filter(pk=int(job_id)).first()
        if self.selected_job is None:
            self.job_filter_error = True
            return queryset.none()

        return queryset.filter(job=self.selected_job)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jobs'] = Job.objects.order_by('title')
        context['selected_job'] = getattr(self, 'selected_job', None)
        context['job_filter_error'] = getattr(self, 'job_filter_error', False)
        return context


# For the Job CRUD
class JobListView(BaseListView):
    template_name = 'backend/jobs/list.html'
    model = Job
    add_url = reverse_lazy('job_create')

    def get_queryset(self):
        return super().get_queryset().annotate(
            application_count=Count('jobapplication'),
        ).order_by('-created_at', '-pk')


class JobDeleteView(BaseDeleteView):
    model = Job
    success_url = reverse_lazy('jobs')


class JobStatusView(BaseStatusView):
    model = Job
    success_url = reverse_lazy('jobs')


class JobPositionView(BaseStatusView):
    model = Job
    success_url = reverse_lazy('jobs')
    field_name = 'is_closed'


class JobCreateView(BaseCreateView):
    template_name = 'backend/jobs/add.html'
    model = Job
    form_class = JobForm
    success_url = reverse_lazy('jobs')


class JobUpdateView(BaseUpdateView):
    template_name = 'backend/jobs/add.html'
    model = Job
    form_class = JobForm
    success_url = reverse_lazy('jobs')


# For the JobInterestArea CRUD
class JobInterestAreaListView(BaseListView):
    template_name = 'backend/job-areas/list.html'
    model = JobInterestArea
    add_url = reverse_lazy('job_area_create')


class JobInterestAreaDeleteView(BaseDeleteView):
    model = JobInterestArea
    success_url = reverse_lazy('job_areas')


class JobInterestAreaStatusView(BaseStatusView):
    model = JobInterestArea
    success_url = reverse_lazy('job_areas')


class JobInterestAreaCreateView(BaseCreateView):
    template_name = 'backend/job-areas/add.html'
    model = JobInterestArea
    form_class = JobInterestAreaForm
    success_url = reverse_lazy('job_areas')


class JobInterestAreaUpdateView(BaseUpdateView):
    template_name = 'backend/job-areas/add.html'
    model = JobInterestArea
    form_class = JobInterestAreaForm
    success_url = reverse_lazy('job_areas')



# For the Testimonials CRUD

class TestimonialListView(BaseListView):
    template_name = 'backend/common/testimonials/list.html'
    model = Testimonial
    add_url = reverse_lazy('testimonial_create')


class TestimonialDeleteView(BaseDeleteView):
    model = Testimonial
    success_url = reverse_lazy('testimonials')


class TestimonialStatusView(BaseStatusView):
    model = Testimonial
    success_url = reverse_lazy('testimonials')


class TestimonialCreateView(BaseCreateView):
    template_name = 'backend/common/testimonials/add.html'
    model = Testimonial
    form_class = TestimonialForm
    success_url = reverse_lazy('testimonials')


class TestimonialUpdateView(BaseUpdateView):
    template_name = 'backend/common/testimonials/add.html'
    model = Testimonial
    form_class = TestimonialForm
    success_url = reverse_lazy('testimonials')


# For the Partners CRUD

class PartnerListView(BaseListView):
    template_name = 'backend/common/partners/list.html'
    model = Partner
    add_url = reverse_lazy('partner_create')


class PartnerDeleteView(BaseDeleteView):
    model = Partner
    success_url = reverse_lazy('partners')


class PartnerStatusView(BaseStatusView):
    model = Partner
    success_url = reverse_lazy('partners')


class PartnerCreateView(BaseCreateView):
    template_name = 'backend/common/partners/add.html'
    model = Partner
    form_class = PartnerForm
    success_url = reverse_lazy('partners')


class PartnerUpdateView(BaseUpdateView):
    template_name = 'backend/common/partners/add.html'
    model = Partner
    form_class = PartnerForm
    success_url = reverse_lazy('partners')


# For the Certificate CRUD
class CertificateListView(BaseListView):
    template_name = 'backend/common/certificates/list.html'
    model = Certificate
    add_url = reverse_lazy('certificate_create')


class CertificateDeleteView(BaseDeleteView):
    model = Certificate
    success_url = reverse_lazy('certificates')


class CertificateStatusView(BaseStatusView):
    model = Certificate
    success_url = reverse_lazy('certificates')


class CertificateCreateView(BaseCreateView):
    template_name = 'backend/common/certificates/add.html'
    model = Certificate
    form_class = CertificateForm
    success_url = reverse_lazy('certificates')


class CertificateUpdateView(BaseUpdateView):
    template_name = 'backend/common/certificates/add.html'
    model = Certificate
    form_class = CertificateForm
    success_url = reverse_lazy('certificates')


# For the Call To Action CRUD
class CallToActionListView(BaseListView):
    template_name = 'backend/common/call-to-actions/list.html'
    model = CallToAction
    add_url = reverse_lazy('call_to_action_create')


class CallToActionDeleteView(BaseDeleteView):
    model = CallToAction
    success_url = reverse_lazy('call_to_actions')


class CallToActionStatusView(BaseStatusView):
    model = CallToAction
    success_url = reverse_lazy('call_to_actions')


class CallToActionCreateView(BaseCreateView):
    template_name = 'backend/common/call-to-actions/add.html'
    model = CallToAction
    form_class = CallToActionForm
    success_url = reverse_lazy('call_to_actions')


class CallToActionUpdateView(BaseUpdateView):
    template_name = 'backend/common/call-to-actions/add.html'
    model = CallToAction
    form_class = CallToActionForm
    success_url = reverse_lazy('call_to_actions')

# For the Banner CRUD
class BannerListView(BaseListView):
    template_name = 'backend/banners/list.html'
    model = Banner
    add_url = reverse_lazy('banner_create')

    def get_queryset(self):
        return super().get_queryset().filter(type=Banner.Category.VIDEO)


class BannerDeleteView(BaseDeleteView):
    model = Banner
    success_url = reverse_lazy('banners')


class BannerStatusView(BaseStatusView):
    model = Banner
    success_url = reverse_lazy('banners')


class BannerCreateView(BaseCreateView):
    template_name = 'backend/banners/add.html'
    model = Banner
    form_class = BannerForm
    success_url = reverse_lazy('banners')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        banner_type = 'video'
        kwargs.update({'banner_type': banner_type})
        return kwargs


class BannerUpdateView(BaseUpdateView):
    template_name = 'backend/banners/add.html'
    model = Banner
    form_class = BannerForm
    success_url = reverse_lazy('banners')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs.update({'banner_type': 'video'})
        return kwargs


# For the DataCenterService CRUD
class DataCenterServiceListView(BaseListView):
    template_name = 'backend/data-center-services/list.html'
    model = DataCenterService
    add_url = reverse_lazy('data_center_service_create')


class DataCenterServiceDeleteView(BaseDeleteView):
    model = DataCenterService
    success_url = reverse_lazy('data_center_services')


class DataCenterServiceStatusView(BaseStatusView):
    model = DataCenterService
    success_url = reverse_lazy('data_center_services')


class DataCenterServiceCreateView(BaseCreateView):
    template_name = 'backend/data-center-services/add.html'
    model = DataCenterService
    form_class = DataCenterServiceForm
    success_url = reverse_lazy('data_center_services')


class DataCenterServiceUpdateView(BaseUpdateView):
    template_name = 'backend/data-center-services/add.html'
    model = DataCenterService
    form_class = DataCenterServiceForm
    success_url = reverse_lazy('data_center_services')


# For the CompanyProfile CRUD
class CompanyProfileListView(BaseListView):
    template_name = 'backend/company-profiles/list.html'
    model = CompanyProfile
    add_url = reverse_lazy('company_profile_create')


class CompanyProfileDeleteView(BaseDeleteView):
    model = CompanyProfile
    success_url = reverse_lazy('company_profiles')


class CompanyProfileStatusView(BaseStatusView):
    model = CompanyProfile
    success_url = reverse_lazy('company_profiles')


class CompanyProfileCreateView(BaseCreateView):
    template_name = 'backend/company-profiles/add.html'
    model = CompanyProfile
    form_class = CompanyProfileForm
    success_url = reverse_lazy('company_profiles')


class CompanyProfileUpdateView(BaseUpdateView):
    template_name = 'backend/company-profiles/add.html'
    model = CompanyProfile
    form_class = CompanyProfileForm
    success_url = reverse_lazy('company_profiles')

# For the WorkWithUs CRUD
class WorkWithUsListView(BaseListView):
    template_name = 'backend/work-with-us/list.html'
    model = WorkWithUs
    add_url = reverse_lazy('work_with_us_create')


class WorkWithUsDeleteView(BaseDeleteView):
    model = WorkWithUs
    success_url = reverse_lazy('work_with_us')


class WorkWithUsStatusView(BaseStatusView):
    model = WorkWithUs
    success_url = reverse_lazy('work_with_us')


class WorkWithUsCreateView(BaseCreateView):
    template_name = 'backend/work-with-us/add.html'
    model = WorkWithUs
    form_class = WorkWithUsForm
    success_url = reverse_lazy('work_with_us')


class WorkWithUsUpdateView(BaseUpdateView):
    template_name = 'backend/work-with-us/add.html'
    model = WorkWithUs
    form_class = WorkWithUsForm
    success_url = reverse_lazy('work_with_us')


# For the Faq CRUD
class FaqListView(BaseListView):
    template_name = 'backend/faq/list.html'
    model = Faq
    add_url = reverse_lazy('faq_create')


class FaqDeleteView(BaseDeleteView):
    model = Faq
    success_url = reverse_lazy('faq_list')


class FaqStatusView(BaseStatusView):
    model = Faq
    success_url = reverse_lazy('faq_list')


class FaqCreateView(BaseCreateView):
    template_name = 'backend/faq/add.html'
    model = Faq
    form_class = FaqForm
    success_url = reverse_lazy('faq_list')


class FaqUpdateView(BaseUpdateView):
    template_name = 'backend/faq/add.html'
    model = Faq
    form_class = FaqForm
    success_url = reverse_lazy('faq_list')

# For the Gallery CRUD
class GalleryListView(BaseListView):
    template_name = 'backend/galleries/list.html'
    model = Gallery
    add_url = reverse_lazy('gallery_create')


class GalleryDeleteView(BaseDeleteView):
    model = Gallery
    success_url = reverse_lazy('galleries')


class GalleryStatusView(BaseStatusView):
    model = Gallery
    success_url = reverse_lazy('galleries')


class GalleryCreateView(BaseCreateView):
    template_name = 'backend/galleries/add.html'
    model = Gallery
    form_class = GalleryForm
    success_url = reverse_lazy('galleries')


class GalleryUpdateView(BaseUpdateView):
    template_name = 'backend/galleries/add.html'
    model = Gallery
    form_class = GalleryForm
    success_url = reverse_lazy('galleries')


# For the AboutGNOC CRUD
class AboutGNOCListView(BaseListView):
    template_name = 'backend/about-gnoc/list.html'
    model = AboutGNOC
    add_url = reverse_lazy('about_gnoc_create')


class AboutGNOCDeleteView(BaseDeleteView):
    model = AboutGNOC
    success_url = reverse_lazy('about_gnoc')


class AboutGNOCStatusView(BaseStatusView):
    model = AboutGNOC
    success_url = reverse_lazy('about_gnoc')


class AboutGNOCCreateView(BaseCreateView):
    template_name = 'backend/about-gnoc/add.html'
    model = AboutGNOC
    form_class = AboutGNOCForm
    success_url = reverse_lazy('about_gnoc')


class AboutGNOCUpdateView(BaseUpdateView):
    template_name = 'backend/about-gnoc/add.html'
    model = AboutGNOC
    form_class = AboutGNOCForm
    success_url = reverse_lazy('about_gnoc')


# For the GNOCFeature CRUD
class GNOCFeatureListView(BaseListView):
    template_name = 'backend/gnoc-features/list.html'
    model = GNOCFeature
    add_url = reverse_lazy('gnoc_feature_create')


class GNOCFeatureDeleteView(BaseDeleteView):
    model = GNOCFeature
    success_url = reverse_lazy('gnoc_features')


class GNOCFeatureStatusView(BaseStatusView):
    model = GNOCFeature
    success_url = reverse_lazy('gnoc_features')


class GNOCFeatureCreateView(BaseCreateView):
    template_name = 'backend/gnoc-features/add.html'
    model = GNOCFeature
    form_class = GNOCFeatureForm
    success_url = reverse_lazy('gnoc_features')


class GNOCFeatureUpdateView(BaseUpdateView):
    template_name = 'backend/gnoc-features/add.html'
    model = GNOCFeature
    form_class = GNOCFeatureForm
    success_url = reverse_lazy('gnoc_features')


# For the ExclusiveOffer CRUD
class ExclusiveOfferListView(BaseListView):
    template_name = 'backend/exclusive-offers/list.html'
    model = ExclusiveOffer
    add_url = reverse_lazy('exclusive_offer_create')


class ExclusiveOfferDeleteView(BaseDeleteView):
    model = ExclusiveOffer
    success_url = reverse_lazy('exclusive_offers')


class ExclusiveOfferStatusView(BaseStatusView):
    model = ExclusiveOffer
    success_url = reverse_lazy('exclusive_offers')


class ExclusiveOfferCreateView(BaseCreateView):
    template_name = 'backend/exclusive-offers/add.html'
    model = ExclusiveOffer
    form_class = ExclusiveOfferForm
    success_url = reverse_lazy('exclusive_offers')


class ExclusiveOfferUpdateView(BaseUpdateView):
    template_name = 'backend/exclusive-offers/add.html'
    model = ExclusiveOffer
    form_class = ExclusiveOfferForm
    success_url = reverse_lazy('exclusive_offers')


# For the Facility CRUD
class FacilityListView(BaseListView):
    template_name = 'backend/facilities/list.html'
    model = Facility
    add_url = reverse_lazy('facility_create')


class FacilityDeleteView(BaseDeleteView):
    model = Facility
    success_url = reverse_lazy('facilities')


class FacilityStatusView(BaseStatusView):
    model = Facility
    success_url = reverse_lazy('facilities')


class FacilityCreateView(BaseCreateView):
    template_name = 'backend/facilities/add.html'
    model = Facility
    form_class = FacilityForm
    success_url = reverse_lazy('facilities')


class FacilityUpdateView(BaseUpdateView):
    template_name = 'backend/facilities/add.html'
    model = Facility
    form_class = FacilityForm
    success_url = reverse_lazy('facilities')


# For the BlogCategory CRUD
class BlogCategoryListView(BaseListView):
    template_name = 'backend/blog-categories/list.html'
    model = BlogCategory
    add_url = reverse_lazy('blog_category_create')


class BlogCategoryDeleteView(BaseDeleteView):
    model = BlogCategory
    success_url = reverse_lazy('blog_categories')


class BlogCategoryStatusView(BaseStatusView):
    model = BlogCategory
    success_url = reverse_lazy('blog_categories')


class BlogCategoryCreateView(BaseCreateView):
    template_name = 'backend/blog-categories/add.html'
    model = BlogCategory
    form_class = BlogCategoryForm
    success_url = reverse_lazy('blog_categories')

class BlogCategoryUpdateView(BaseUpdateView):
    template_name = 'backend/blog-categories/add.html'
    model = BlogCategory
    form_class = BlogCategoryForm
    success_url = reverse_lazy('blog_categories')


# For the Blog CRUD
class BlogListView(BaseListView):
    template_name = 'backend/blogs/list.html'
    model = Blog
    add_url = reverse_lazy('blog_create')


class BlogDeleteView(BaseDeleteView):
    model = Blog
    success_url = reverse_lazy('blogs')


class BlogStatusView(BaseStatusView):
    model = Blog
    success_url = reverse_lazy('blogs')


class BlogCreateView(BaseCreateView):
    template_name = 'backend/blogs/add.html'
    model = Blog
    form_class = BlogForm
    success_url = reverse_lazy('blogs')


class BlogUpdateView(BaseUpdateView):
    template_name = 'backend/blogs/add.html'
    model = Blog
    form_class = BlogForm
    success_url = reverse_lazy('blogs')


# For the AboutUs CRUD
class AboutUsListView(BaseListView):
    template_name = 'backend/about-us/list.html'
    model = AboutUs
    add_url = reverse_lazy('about_us_create')


class AboutUsDeleteView(BaseDeleteView):
    model = AboutUs
    success_url = reverse_lazy('about_us_list')


class AboutUsStatusView(BaseStatusView):
    model = AboutUs
    success_url = reverse_lazy('about_us_list')


class AboutUsCreateView(BaseCreateView):
    template_name = 'backend/about-us/add.html'
    model = AboutUs
    form_class = AboutUsForm
    success_url = reverse_lazy('about_us_list')


class AboutUsUpdateView(BaseUpdateView):
    template_name = 'backend/about-us/add.html'
    model = AboutUs
    form_class = AboutUsForm
    success_url = reverse_lazy('about_us_list')


# For the OurTeam CRUD
class OurTeamListView(BaseListView):
    template_name = 'backend/our-teams/list.html'
    model = OurTeam
    add_url = reverse_lazy('our_team_create')


class OurTeamDeleteView(BaseDeleteView):
    model = OurTeam
    success_url = reverse_lazy('our_teams')


class OurTeamStatusView(BaseStatusView):
    model = OurTeam
    success_url = reverse_lazy('our_teams')


class OurTeamCreateView(BaseCreateView):
    template_name = 'backend/our-teams/add.html'
    model = OurTeam
    form_class = OurTeamForm
    success_url = reverse_lazy('our_teams')


class OurTeamUpdateView(BaseUpdateView):
    template_name = 'backend/our-teams/add.html'
    model = OurTeam
    form_class = OurTeamForm
    success_url = reverse_lazy('our_teams')


# For the AboutUsContent CRUD
class AboutUsContentListView(BaseListView):
    template_name = 'backend/about-us-features/list.html'
    model = AboutUsContent
    add_url = reverse_lazy('about_us_feature_create')


class AboutUsContentDeleteView(BaseDeleteView):
    model = AboutUsContent
    success_url = reverse_lazy('about_us_features')


class AboutUsContentStatusView(BaseStatusView):
    model = AboutUsContent
    success_url = reverse_lazy('about_us_features')


class AboutUsContentCreateView(BaseCreateView):
    template_name = 'backend/about-us-features/add.html'
    model = AboutUsContent
    form_class = AboutUsContentForm
    success_url = reverse_lazy('about_us_features')


class AboutUsContentUpdateView(BaseUpdateView):
    template_name = 'backend/about-us-features/add.html'
    model = AboutUsContent
    form_class = AboutUsContentForm
    success_url = reverse_lazy('about_us_features')


# For the WhyDatasamudra CRUD
class WhyDatasamudraListView(BaseListView):
    template_name = 'backend/why-us/list.html'
    model = WhyDatasamudra
    add_url = reverse_lazy('why_us_create')


class WhyDatasamudraDeleteView(BaseDeleteView):
    model = WhyDatasamudra
    success_url = reverse_lazy('why_us')


class WhyDatasamudraStatusView(BaseStatusView):
    model = WhyDatasamudra
    success_url = reverse_lazy('why_us')


class WhyDatasamudraCreateView(BaseCreateView):
    template_name = 'backend/why-us/add.html'
    model = WhyDatasamudra
    form_class = WhyDatasamudraForm
    success_url = reverse_lazy('why_us')


class WhyDatasamudraUpdateView(BaseUpdateView):
    template_name = 'backend/why-us/add.html'
    model = WhyDatasamudra
    form_class = WhyDatasamudraForm
    success_url = reverse_lazy('why_us')


# For the Offer CRUD
class OfferListView(BaseListView):
    template_name = 'backend/offers/list.html'
    model = Offer
    add_url = reverse_lazy('offer_create')


class OfferDeleteView(BaseDeleteView):
    model = Offer
    success_url = reverse_lazy('offers')


class OfferStatusView(BaseStatusView):
    model = Offer
    success_url = reverse_lazy('offers')


class OfferCreateView(BaseCreateView):
    template_name = 'backend/offers/add.html'
    model = Offer
    form_class = OfferForm
    success_url = reverse_lazy('offers')


class OfferUpdateView(BaseUpdateView):
    template_name = 'backend/offers/add.html'
    model = Offer
    form_class = OfferForm
    success_url = reverse_lazy('offers')


# For the DataCenter CRUD
class DataCenterListView(BaseListView):
    template_name = 'backend/data-centers/list.html'
    model = DataCenter
    add_url = reverse_lazy('data_center_create')


class DataCenterDeleteView(BaseDeleteView):
    model = DataCenter
    success_url = reverse_lazy('data_centers')


class DataCenterStatusView(BaseStatusView):
    model = DataCenter
    success_url = reverse_lazy('data_centers')


class DataCenterCreateView(BaseCreateView):
    template_name = 'backend/data-centers/add.html'
    model = DataCenter
    form_class = DataCenterForm
    success_url = reverse_lazy('data_centers')


class DataCenterUpdateView(BaseUpdateView):
    template_name = 'backend/data-centers/add.html'
    model = DataCenter
    form_class = DataCenterForm
    success_url = reverse_lazy('data_centers')


# For the DataCenterFacility CRUD
class DataCenterFacilityListView(BaseListView):
    template_name = 'backend/data-center-facilities/list.html'
    model = DataCenterFacility
    add_url = reverse_lazy('data_center_facility_create')
    

class DataCenterFacilityDeleteView(BaseDeleteView):
    model = DataCenterFacility
    success_url = reverse_lazy('data_center_facilities')


class DataCenterFacilityStatusView(BaseStatusView):
    model = DataCenterFacility
    success_url = reverse_lazy('data_center_facilities')


class DataCenterFacilityCreateView(BaseCreateView):
    template_name = 'backend/data-center-facilities/add.html'
    model = DataCenterFacility
    form_class = DataCenterFacilityForm
    success_url = reverse_lazy('data_center_facilities')


class DataCenterFacilityUpdateView(BaseUpdateView):
    template_name = 'backend/data-center-facilities/add.html'
    model = DataCenterFacility
    form_class = DataCenterFacilityForm
    success_url = reverse_lazy('data_center_facilities')


# For the Brochure CRUD
class BrochureListView(BaseListView):
    template_name = 'backend/brochures/list.html'
    model = Brochure
    add_url = reverse_lazy('brochure_create')
    

class BrochureDeleteView(BaseDeleteView):
    model = Brochure
    success_url = reverse_lazy('brochures')


class BrochureStatusView(BaseStatusView):
    model = Brochure
    success_url = reverse_lazy('brochures')


class BrochureCreateView(BaseCreateView):
    template_name = 'backend/brochures/add.html'
    model = Brochure
    form_class = BrochureForm
    success_url = reverse_lazy('brochures')


class BrochureUpdateView(BaseUpdateView):
    template_name = 'backend/brochures/add.html'
    model = Brochure
    form_class = BrochureForm
    success_url = reverse_lazy('brochures')


# For the Service CRUD
class ServiceListView(BaseListView):
    template_name = 'backend/services/list.html'
    model = Service
    add_url = reverse_lazy('service_create')

    def _get_services_section(self):
        return HomepageSection.objects.filter(
            section_key=HomepageSection.Section.SERVICES
        ).first()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if 'section_form' not in context:
            section = self._get_services_section()
            context['section_form'] = ServicesSectionForm(
                instance=section,
                initial={'section_key': HomepageSection.Section.SERVICES},
            )
        return context

    def post(self, request, *args, **kwargs):
        section = self._get_services_section()
        required_perm = (
            'smart_header.change_homepagesection'
            if section
            else 'smart_header.add_homepagesection'
        )
        if not request.user.has_perm(required_perm):
            return self.handle_no_permission()

        form = ServicesSectionForm(request.POST, instance=section)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.section_key = HomepageSection.Section.SERVICES
            obj.save()
            messages.success(request, 'Solutions & Services section header saved.')
            return redirect('services')

        self.object_list = self.get_queryset()
        return self.render_to_response(self.get_context_data(section_form=form))
    

class ServiceDeleteView(BaseDeleteView):
    model = Service
    success_url = reverse_lazy('services')


class ServiceStatusView(BaseStatusView):
    model = Service
    success_url = reverse_lazy('services')


class ServiceCreateView(BaseCreateView):
    template_name = 'backend/services/add.html'
    model = Service
    form_class = ServiceForm
    success_url = reverse_lazy('services')


class ServiceUpdateView(BaseUpdateView):
    template_name = 'backend/services/add.html'
    model = Service
    form_class = ServiceForm
    success_url = reverse_lazy('services')


# For the ServiceFeature CRUD
class ServiceFeatureListView(BaseListView):
    template_name = 'backend/service-features/list.html'
    model = ServiceFeature
    add_url = reverse_lazy('service_feature_create')
    

class ServiceFeatureDeleteView(BaseDeleteView):
    model = ServiceFeature
    success_url = reverse_lazy('service_features')


class ServiceFeatureStatusView(BaseStatusView):
    model = ServiceFeature
    success_url = reverse_lazy('service_features')


class ServiceFeatureCreateView(BaseCreateView):
    template_name = 'backend/service-features/add.html'
    model = ServiceFeature
    form_class = ServiceFeatureForm
    success_url = reverse_lazy('service_features')


class ServiceFeatureUpdateView(BaseUpdateView):
    template_name = 'backend/service-features/add.html'
    model = ServiceFeature
    form_class = ServiceFeatureForm
    success_url = reverse_lazy('service_features')


# For the PrivacyPolicy CRUD
class PrivacyPolicyListView(BaseListView):
    template_name = 'backend/privacy-policies/list.html'
    model = PrivacyPolicy
    add_url = reverse_lazy('privacy_policy_create')
    

class PrivacyPolicyDeleteView(BaseDeleteView):
    model = PrivacyPolicy
    success_url = reverse_lazy('privacy_policies')


class PrivacyPolicyStatusView(BaseStatusView):
    model = PrivacyPolicy
    success_url = reverse_lazy('privacy_policies')


class PrivacyPolicyCreateView(BaseCreateView):
    template_name = 'backend/privacy-policies/add.html'
    model = PrivacyPolicy
    form_class = PrivacyPolicyForm
    success_url = reverse_lazy('privacy_policies')


class PrivacyPolicyUpdateView(BaseUpdateView):
    template_name = 'backend/privacy-policies/add.html'
    model = PrivacyPolicy
    form_class = PrivacyPolicyForm
    success_url = reverse_lazy('privacy_policies')


# For the TermsAndCondition CRUD
class TermsAndConditionListView(BaseListView):
    template_name = 'backend/terms-and-conditions/list.html'
    model = TermsAndCondition
    add_url = reverse_lazy('terms_and_condition_create')
    

class TermsAndConditionDeleteView(BaseDeleteView):
    model = TermsAndCondition
    success_url = reverse_lazy('terms_and_conditions')


class TermsAndConditionStatusView(BaseStatusView):
    model = TermsAndCondition
    success_url = reverse_lazy('terms_and_conditions')


class TermsAndConditionCreateView(BaseCreateView):
    template_name = 'backend/terms-and-conditions/add.html'
    model = TermsAndCondition
    form_class = TermsAndConditionForm
    success_url = reverse_lazy('terms_and_conditions')


class TermsAndConditionUpdateView(BaseUpdateView):
    template_name = 'backend/terms-and-conditions/add.html'
    model = TermsAndCondition
    form_class = TermsAndConditionForm
    success_url = reverse_lazy('terms_and_conditions')


# For the ContactUs CRUD
class ContactUsListView(BaseListView):
    template_name = 'backend/contact-us/list.html'
    model = ContactUs
    add_url = reverse_lazy('contact_us_create')
    

class ContactUsDeleteView(BaseDeleteView):
    model = ContactUs
    success_url = reverse_lazy('contact_uss')


class ContactUsStatusView(BaseStatusView):
    model = ContactUs
    success_url = reverse_lazy('contact_uss')


class ContactUsCreateView(BaseCreateView):
    template_name = 'backend/contact-us/add.html'
    model = ContactUs
    form_class = ContactUsForm
    success_url = reverse_lazy('contact_uss')


class ContactUsUpdateView(BaseUpdateView):
    template_name = 'backend/contact-us/add.html'
    model = ContactUs
    form_class = ContactUsForm
    success_url = reverse_lazy('contact_uss')


# For the SectionWhyDatasamudra CRUD
class SectionWhyDatasamudraListView(BaseListView):
    template_name = 'backend/section-why-us/list.html'
    model = SectionWhyDatasamudra
    add_url = reverse_lazy('section_why_us_create')
    

class SectionWhyDatasamudraDeleteView(BaseDeleteView):
    model = SectionWhyDatasamudra
    success_url = reverse_lazy('section_why_uss')


class SectionWhyDatasamudraStatusView(BaseStatusView):
    model = SectionWhyDatasamudra
    success_url = reverse_lazy('section_why_uss')


class SectionWhyDatasamudraCreateView(BaseCreateView):
    template_name = 'backend/section-why-us/add.html'
    model = SectionWhyDatasamudra
    form_class = SectionWhyDatasamudraForm
    success_url = reverse_lazy('section_why_uss')


class SectionWhyDatasamudraUpdateView(BaseUpdateView):
    template_name = 'backend/section-why-us/add.html'
    model = SectionWhyDatasamudra
    form_class = SectionWhyDatasamudraForm
    success_url = reverse_lazy('section_why_uss')


# For the SectionBlog CRUD
class SectionBlogListView(BaseListView):
    template_name = 'backend/section-blog/list.html'
    model = SectionBlog
    add_url = reverse_lazy('section_blog_create')
    

class SectionBlogDeleteView(BaseDeleteView):
    model = SectionBlog
    success_url = reverse_lazy('section_blogs')


class SectionBlogStatusView(BaseStatusView):
    model = SectionBlog
    success_url = reverse_lazy('section_blogs')


class SectionBlogCreateView(BaseCreateView):
    template_name = 'backend/section-blog/add.html'
    model = SectionBlog
    form_class = SectionBlogForm
    success_url = reverse_lazy('section_blogs')


class SectionBlogUpdateView(BaseUpdateView):
    template_name = 'backend/section-blog/add.html'
    model = SectionBlog
    form_class = SectionBlogForm
    success_url = reverse_lazy('section_blogs')


# For the SectionClientSay CRUD
class SectionClientSayListView(BaseListView):
    template_name = 'backend/section-client-say/list.html'
    model = SectionClientSay
    add_url = reverse_lazy('section_client_say_create')
    

class SectionClientSayDeleteView(BaseDeleteView):
    model = SectionClientSay
    success_url = reverse_lazy('section_client_says')


class SectionClientSayStatusView(BaseStatusView):
    model = SectionClientSay
    success_url = reverse_lazy('section_client_says')


class SectionClientSayCreateView(BaseCreateView):
    template_name = 'backend/section-client-say/add.html'
    model = SectionClientSay
    form_class = SectionClientSayForm
    success_url = reverse_lazy('section_client_says')


class SectionClientSayUpdateView(BaseUpdateView):
    template_name = 'backend/section-client-say/add.html'
    model = SectionClientSay
    form_class = SectionClientSayForm
    success_url = reverse_lazy('section_client_says')


# For the SectionPartnerExperience CRUD
class SectionPartnerExperienceListView(BaseListView):
    template_name = 'backend/section-partner-experience/list.html'
    model = SectionPartnerExperience
    add_url = reverse_lazy('section_partner_experience_create')
    

class SectionPartnerExperienceDeleteView(BaseDeleteView):
    model = SectionPartnerExperience
    success_url = reverse_lazy('section_partner_experiences')


class SectionPartnerExperienceStatusView(BaseStatusView):
    model = SectionPartnerExperience
    success_url = reverse_lazy('section_partner_experiences')


class SectionPartnerExperienceCreateView(BaseCreateView):
    template_name = 'backend/section-partner-experience/add.html'
    model = SectionPartnerExperience
    form_class = SectionPartnerExperienceForm
    success_url = reverse_lazy('section_partner_experiences')


class SectionPartnerExperienceUpdateView(BaseUpdateView):
    template_name = 'backend/section-partner-experience/add.html'
    model = SectionPartnerExperience
    form_class = SectionPartnerExperienceForm
    success_url = reverse_lazy('section_partner_experiences')


# For the SectionOurCertificate CRUD
class SectionOurCertificateListView(BaseListView):
    template_name = 'backend/section-our-certificate/list.html'
    model = SectionOurCertificate
    add_url = reverse_lazy('section_our_certificate_create')
    

class SectionOurCertificateDeleteView(BaseDeleteView):
    model = SectionOurCertificate
    success_url = reverse_lazy('section_our_certificates')


class SectionOurCertificateStatusView(BaseStatusView):
    model = SectionOurCertificate
    success_url = reverse_lazy('section_our_certificates')


class SectionOurCertificateCreateView(BaseCreateView):
    template_name = 'backend/section-our-certificate/add.html'
    model = SectionOurCertificate
    form_class = SectionOurCertificateForm
    success_url = reverse_lazy('section_our_certificates')


class SectionOurCertificateUpdateView(BaseUpdateView):
    template_name = 'backend/section-our-certificate/add.html'
    model = SectionOurCertificate
    form_class = SectionOurCertificateForm
    success_url = reverse_lazy('section_our_certificates')



# For the SectionDatasamudraFacility CRUD
class SectionDatasamudraFacilityListView(BaseListView):
    template_name = 'backend/section-datasamudra-facility/list.html'
    model = SectionDatasamudraFacility
    add_url = reverse_lazy('section_datasamudra_facility_create')
    

class SectionDatasamudraFacilityDeleteView(BaseDeleteView):
    model = SectionDatasamudraFacility
    success_url = reverse_lazy('section_datasamudra_facilities')


class SectionDatasamudraFacilityStatusView(BaseStatusView):
    model = SectionDatasamudraFacility
    success_url = reverse_lazy('section_datasamudra_facilities')


class SectionDatasamudraFacilityCreateView(BaseCreateView):
    template_name = 'backend/section-datasamudra-facility/add.html'
    model = SectionDatasamudraFacility
    form_class = SectionDatasamudraFacilityForm
    success_url = reverse_lazy('section_datasamudra_facilities')


class SectionDatasamudraFacilityUpdateView(BaseUpdateView):
    template_name = 'backend/section-datasamudra-facility/add.html'
    model = SectionDatasamudraFacility
    form_class = SectionDatasamudraFacilityForm
    success_url = reverse_lazy('section_datasamudra_facilities')



# For the SectionExclusiveOffer CRUD
class SectionExclusiveOfferListView(BaseListView):
    template_name = 'backend/section-exclusive-offer/list.html'
    model = SectionExclusiveOffer
    add_url = reverse_lazy('section_exclusive_offer_create')
    

class SectionExclusiveOfferDeleteView(BaseDeleteView):
    model = SectionExclusiveOffer
    success_url = reverse_lazy('section_exclusive_offers')


class SectionExclusiveOfferStatusView(BaseStatusView):
    model = SectionExclusiveOffer
    success_url = reverse_lazy('section_exclusive_offers')


class SectionExclusiveOfferCreateView(BaseCreateView):
    template_name = 'backend/section-exclusive-offer/add.html'
    model = SectionExclusiveOffer
    form_class = SectionExclusiveOfferForm
    success_url = reverse_lazy('section_exclusive_offers')


class SectionExclusiveOfferUpdateView(BaseUpdateView):
    template_name = 'backend/section-exclusive-offer/add.html'
    model = SectionExclusiveOffer
    form_class = SectionExclusiveOfferForm
    success_url = reverse_lazy('section_exclusive_offers')


# For the SectionCompanyProfile CRUD
class SectionCompanyProfileListView(BaseListView):
    template_name = 'backend/section-company-profile/list.html'
    model = SectionCompanyProfile
    add_url = reverse_lazy('section_company_profile_create')
    

class SectionCompanyProfileDeleteView(BaseDeleteView):
    model = SectionCompanyProfile
    success_url = reverse_lazy('section_company_profiles')


class SectionCompanyProfileStatusView(BaseStatusView):
    model = SectionCompanyProfile
    success_url = reverse_lazy('section_company_profiles')


class SectionCompanyProfileCreateView(BaseCreateView):
    template_name = 'backend/section-company-profile/add.html'
    model = SectionCompanyProfile
    form_class = SectionCompanyProfileForm
    success_url = reverse_lazy('section_company_profiles')


class SectionCompanyProfileUpdateView(BaseUpdateView):
    template_name = 'backend/section-company-profile/add.html'
    model = SectionCompanyProfile
    form_class = SectionCompanyProfileForm
    success_url = reverse_lazy('section_company_profiles')


# For the SectionDataCenterService CRUD
class SectionDataCenterServiceListView(BaseListView):
    template_name = 'backend/section-data-center-service/list.html'
    model = SectionDataCenterService
    add_url = reverse_lazy('section_data_center_service_create')
    

class SectionDataCenterServiceDeleteView(BaseDeleteView):
    model = SectionDataCenterService
    success_url = reverse_lazy('section_data_center_services')


class SectionDataCenterServiceStatusView(BaseStatusView):
    model = SectionDataCenterService
    success_url = reverse_lazy('section_data_center_services')


class SectionDataCenterServiceCreateView(BaseCreateView):
    template_name = 'backend/section-data-center-service/add.html'
    model = SectionDataCenterService
    form_class = SectionDataCenterServiceForm
    success_url = reverse_lazy('section_data_center_services')


class SectionDataCenterServiceUpdateView(BaseUpdateView):
    template_name = 'backend/section-data-center-service/add.html'
    model = SectionDataCenterService
    form_class = SectionDataCenterServiceForm
    success_url = reverse_lazy('section_data_center_services')



# For the SeoMetaData CRUD
class SeoMetaDataCreateView(BaseCreateView):
    template_name = 'backend/seo/add.html'
    model = SeoMetaData
    form_class = SeoMetaDataForm
    success_url = reverse_lazy('dashboard')


class SeoMetaDataUpdateView(BaseUpdateView):
    template_name = 'backend/seo/add.html'
    model = SeoMetaData
    form_class = SeoMetaDataForm
    success_url = reverse_lazy('dashboard')



# For the ChatWithUs CRUD
class ChatWithUsListView(BaseListView):
    template_name = 'backend/chat-with-us/list.html'
    model = ChatWithUs
    add_url = reverse_lazy('chat_with_us_create')
    

class ChatWithUsDeleteView(BaseDeleteView):
    model = ChatWithUs
    success_url = reverse_lazy('chat_with_us')


class ChatWithUsStatusView(BaseStatusView):
    model = ChatWithUs
    success_url = reverse_lazy('chat_with_us')


class ChatWithUsCreateView(BaseCreateView):
    template_name = 'backend/chat-with-us/add.html'
    model = ChatWithUs
    form_class = ChatWithUsForm
    success_url = reverse_lazy('chat_with_us')


class ChatWithUsUpdateView(BaseUpdateView):
    template_name = 'backend/chat-with-us/add.html'
    model = ChatWithUs
    form_class = ChatWithUsForm
    success_url = reverse_lazy('chat_with_us')



# For the AboutCareer CRUD
class AboutCareerListView(BaseListView):
    template_name = 'backend/about-career/list.html'
    model = AboutCareer
    add_url = reverse_lazy('about_career_create')


class AboutCareerDeleteView(BaseDeleteView):
    model = AboutCareer
    success_url = reverse_lazy('about_career_list')


class AboutCareerStatusView(BaseStatusView):
    model = AboutCareer
    success_url = reverse_lazy('about_career_list')


class AboutCareerCreateView(BaseCreateView):
    template_name = 'backend/about-career/add.html'
    model = AboutCareer
    form_class = AboutCareerForm
    success_url = reverse_lazy('about_career_list')


class AboutCareerUpdateView(BaseUpdateView):
    template_name = 'backend/about-career/add.html'
    model = AboutCareer
    form_class = AboutCareerForm
    success_url = reverse_lazy('about_career_list')


# For the AboutOffer CRUD
class AboutOfferListView(BaseListView):
    template_name = 'backend/about-offer/list.html'
    model = AboutOffer
    add_url = reverse_lazy('about_offer_create')

class AboutOfferDeleteView(BaseDeleteView):
    model = AboutOffer
    success_url = reverse_lazy('about_offer_list')

class AboutOfferStatusView(BaseStatusView):
    model = AboutOffer
    success_url = reverse_lazy('about_offer_list')

class AboutOfferCreateView(BaseCreateView):
    template_name = 'backend/about-offer/add.html'
    model = AboutOffer
    form_class = AboutOfferForm
    success_url = reverse_lazy('about_offer_list')

class AboutOfferUpdateView(BaseUpdateView):
    template_name = 'backend/about-offer/add.html'
    model = AboutOffer
    form_class = AboutOfferForm
    success_url = reverse_lazy('about_offer_list')


# For the AboutPayment CRUD
class AboutPaymentListView(BaseListView):
    template_name = 'backend/about-payment/list.html'
    model = AboutPayment
    add_url = reverse_lazy('about_payment_create')

class AboutPaymentDeleteView(BaseDeleteView):
    model = AboutPayment
    success_url = reverse_lazy('about_payment_list')

class AboutPaymentStatusView(BaseStatusView):
    model = AboutPayment
    success_url = reverse_lazy('about_payment_list')

class AboutPaymentCreateView(BaseCreateView):
    template_name = 'backend/about-payment/add.html'
    model = AboutPayment
    form_class = AboutPaymentForm
    success_url = reverse_lazy('about_payment_list')

class AboutPaymentUpdateView(BaseUpdateView):
    template_name = 'backend/about-payment/add.html'
    model = AboutPayment
    form_class = AboutPaymentForm
    success_url = reverse_lazy('about_payment_list')

# For the AboutFaq CRUD
class AboutFaqListView(BaseListView):
    template_name = 'backend/about-faq/list.html'
    model = AboutFaq
    add_url = reverse_lazy('about_faq_create')

class AboutFaqDeleteView(BaseDeleteView):
    model = AboutFaq
    success_url = reverse_lazy('about_faq_list')

class AboutFaqStatusView(BaseStatusView):
    model = AboutFaq
    success_url = reverse_lazy('about_faq_list')

class AboutFaqCreateView(BaseCreateView):
    template_name = 'backend/about-faq/add.html'
    model = AboutFaq
    form_class = AboutFaqForm
    success_url = reverse_lazy('about_faq_list')

class AboutFaqUpdateView(BaseUpdateView):
    template_name = 'backend/about-faq/add.html'
    model = AboutFaq
    form_class = AboutFaqForm
    success_url = reverse_lazy('about_faq_list')

# For the AboutBrochure CRUD
class AboutBrochureListView(BaseListView):
    template_name = 'backend/about-brochure/list.html'
    model = AboutBrochure
    add_url = reverse_lazy('about_brochure_create')

class AboutBrochureDeleteView(BaseDeleteView):
    model = AboutBrochure
    success_url = reverse_lazy('about_brochure_list')

class AboutBrochureStatusView(BaseStatusView):
    model = AboutBrochure
    success_url = reverse_lazy('about_brochure_list')

class AboutBrochureCreateView(BaseCreateView):
    template_name = 'backend/about-brochure/add.html'
    model = AboutBrochure
    form_class = AboutBrochureForm
    success_url = reverse_lazy('about_brochure_list')

class AboutBrochureUpdateView(BaseUpdateView):
    template_name = 'backend/about-brochure/add.html'
    model = AboutBrochure
    form_class = AboutBrochureForm
    success_url = reverse_lazy('about_brochure_list')

# For the AboutContactUs CRUD
class AboutContactUsListView(BaseListView):
    template_name = 'backend/about-contact-us/list.html'
    model = AboutContactUs
    add_url = reverse_lazy('about_contact_us_create')

class AboutContactUsDeleteView(BaseDeleteView):
    model = AboutContactUs
    success_url = reverse_lazy('about_contact_us_list')

class AboutContactUsStatusView(BaseStatusView):
    model = AboutContactUs
    success_url = reverse_lazy('about_contact_us_list')

class AboutContactUsCreateView(BaseCreateView):
    template_name = 'backend/about-contact-us/add.html'
    model = AboutContactUs
    form_class = AboutContactUsForm
    success_url = reverse_lazy('about_contact_us_list')

class AboutContactUsUpdateView(BaseUpdateView):
    template_name = 'backend/about-contact-us/add.html'
    model = AboutContactUs
    form_class = AboutContactUsForm
    success_url = reverse_lazy('about_contact_us_list')


# For the AboutDatasamudra CRUD
class AboutDatasamudraListView(BaseListView):
    template_name = 'backend/about-datasamudra/list.html'
    model = AboutDatasamudra
    add_url = reverse_lazy('about_datasamudra_create')

class AboutDatasamudraDeleteView(BaseDeleteView):
    model = AboutDatasamudra
    success_url = reverse_lazy('about_datasamudra_list')

class AboutDatasamudraStatusView(BaseStatusView):
    model = AboutDatasamudra
    success_url = reverse_lazy('about_datasamudra_list')

class AboutDatasamudraCreateView(BaseCreateView):
    template_name = 'backend/about-datasamudra/add.html'
    model = AboutDatasamudra
    form_class = AboutDatasamudraForm
    success_url = reverse_lazy('about_datasamudra_list')

class AboutDatasamudraUpdateView(BaseUpdateView):
    template_name = 'backend/about-datasamudra/add.html'
    model = AboutDatasamudra
    form_class = AboutDatasamudraForm
    success_url = reverse_lazy('about_datasamudra_list')

# For the AboutGallery CRUD
class AboutGalleryListView(BaseListView):
    template_name = 'backend/about-gallery/list.html'
    model = AboutGallery
    add_url = reverse_lazy('about_gallery_create')

class AboutGalleryDeleteView(BaseDeleteView):
    model = AboutGallery
    success_url = reverse_lazy('about_gallery_list')

class AboutGalleryStatusView(BaseStatusView):
    model = AboutGallery
    success_url = reverse_lazy('about_gallery_list')

class AboutGalleryCreateView(BaseCreateView):
    template_name = 'backend/about-gallery/add.html'
    model = AboutGallery
    form_class = AboutGalleryForm
    success_url = reverse_lazy('about_gallery_list')

class AboutGalleryUpdateView(BaseUpdateView):
    template_name = 'backend/about-gallery/add.html'
    model = AboutGallery
    form_class = AboutGalleryForm
    success_url = reverse_lazy('about_gallery_list')


# For the AboutPartner CRUD
class AboutPartnerListView(BaseListView):
    template_name = 'backend/about-partner/list.html'
    model = AboutPartner
    add_url = reverse_lazy('about_partner_create')

class AboutPartnerDeleteView(BaseDeleteView):
    model = AboutPartner
    success_url = reverse_lazy('about_partner_list')

class AboutPartnerStatusView(BaseStatusView):
    model = AboutPartner
    success_url = reverse_lazy('about_partner_list')

class AboutPartnerCreateView(BaseCreateView):
    template_name = 'backend/about-partner/add.html'
    model = AboutPartner
    form_class = AboutPartnerForm
    success_url = reverse_lazy('about_partner_list')

class AboutPartnerUpdateView(BaseUpdateView):
    template_name = 'backend/about-partner/add.html'
    model = AboutPartner
    form_class = AboutPartnerForm
    success_url = reverse_lazy('about_partner_list')



# For the Event CRUD
class EventListView(BaseListView):
    template_name = 'backend/event/list.html'
    model = Event
    add_url = reverse_lazy('event_create')

class EventDeleteView(BaseDeleteView):
    model = Event
    success_url = reverse_lazy('event_list')

class EventStatusView(BaseStatusView):
    model = Event
    success_url = reverse_lazy('event_list')

class EventImageFormMixin:
    def _build_inline_formsets(self, instance=None, data=None):
        agenda_formset = EventAgendaItemFormSet(
            data=data,
            instance=instance,
            prefix='agenda',
        )
        speaker_formset = EventSpeakerFormSet(
            data=data,
            instance=instance,
            prefix='speakers',
        )
        return agenda_formset, speaker_formset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        event = getattr(self, 'object', None)
        event_images = []

        if 'agenda_formset' not in context or 'speaker_formset' not in context:
            post_data = self.request.POST if self.request.method == 'POST' else None
            agenda_formset, speaker_formset = self._build_inline_formsets(
                instance=event if event and event.pk else None,
                data=post_data,
            )
            context.setdefault('agenda_formset', agenda_formset)
            context.setdefault('speaker_formset', speaker_formset)

        if event and event.pk:
            featured_image_name = event.featured_image.name if event.featured_image else None
            featured_image_in_gallery = False

            for gallery_image in event.images.all():
                is_banner = gallery_image.image.name == featured_image_name
                featured_image_in_gallery = featured_image_in_gallery or is_banner
                event_images.append({
                    'key': f'gallery:{gallery_image.pk}',
                    'image_url': gallery_image.image.url,
                    'alt': gallery_image.image.name,
                    'is_banner': is_banner,
                })

            if featured_image_name and not featured_image_in_gallery:
                event_images.append({
                    'key': 'featured',
                    'image_url': event.featured_image.url,
                    'alt': event.title,
                    'is_banner': True,
                })

        context['event_images'] = event_images
        return context

    @transaction.atomic
    def form_valid(self, form):
        instance = getattr(self, 'object', None)
        agenda_formset, speaker_formset = self._build_inline_formsets(
            instance=instance if instance and instance.pk else None,
            data=self.request.POST,
        )
        if not agenda_formset.is_valid() or not speaker_formset.is_valid():
            return self.render_to_response(
                self.get_context_data(
                    form=form,
                    agenda_formset=agenda_formset,
                    speaker_formset=speaker_formset,
                )
            )

        response = super().form_valid(form)
        event = self.object

        agenda_formset.instance = event
        agenda_formset.save()

        speaker_formset.instance = event
        speaker_formset.save()

        deleted_ids = form.cleaned_data['deleted_image_ids']
        deleted_gallery_images = list(event.images.filter(pk__in=deleted_ids))
        paths_to_delete = {image.image.name for image in deleted_gallery_images}
        old_featured_path = event.featured_image.name if event.featured_image else None
        delete_featured_image = self.request.POST.get('delete-featured-image') == '1'
        featured_was_in_gallery = (
            EventGallery.objects.filter(event=event, image=old_featured_path).exists()
            if old_featured_path
            else False
        )

        for gallery_image in deleted_gallery_images:
            gallery_image.delete()

        if delete_featured_image and old_featured_path:
            paths_to_delete.add(old_featured_path)

        if old_featured_path and not delete_featured_image and not featured_was_in_gallery:
            EventGallery.objects.create(event=event, image=old_featured_path)

        uploaded_gallery_images = [
            EventGallery.objects.create(event=event, image=image)
            for image in form.cleaned_data['images']
        ]

        banner_image = form.cleaned_data['banner_image']
        if banner_image == 'featured':
            banner_path = old_featured_path
        elif banner_image.startswith('gallery:'):
            gallery_image_id = int(banner_image.partition(':')[2])
            banner_path = event.images.get(pk=gallery_image_id).image.name
        elif banner_image.startswith('upload:'):
            image_index = int(banner_image.partition(':')[2])
            banner_path = uploaded_gallery_images[image_index].image.name
        else:
            banner_path = None

        banner_was_deleted = old_featured_path in paths_to_delete if old_featured_path else False
        if not banner_path and banner_was_deleted:
            replacement_image = event.images.order_by('pk').first()
            if replacement_image:
                banner_path = replacement_image.image.name

        event.featured_image = banner_path
        event.save(update_fields=['featured_image'])

        if paths_to_delete:
            transaction.on_commit(
                lambda: self._delete_unreferenced_event_images(paths_to_delete)
            )

        return response

    @staticmethod
    def _delete_unreferenced_event_images(image_paths):
        for image_path in image_paths:
            is_gallery_image = EventGallery.objects.filter(image=image_path).exists()
            is_featured_image = Event.objects.filter(featured_image=image_path).exists()
            if not is_gallery_image and not is_featured_image:
                default_storage.delete(image_path)


class EventCreateView(EventImageFormMixin, BaseCreateView):
    template_name = 'backend/event/add.html'
    model = Event
    form_class = EventForm
    success_url = reverse_lazy('event_list')


class EventUpdateView(EventImageFormMixin, BaseUpdateView):
    template_name = 'backend/event/add.html'
    model = Event
    form_class = EventForm
    success_url = reverse_lazy('event_list')
