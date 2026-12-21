from django.shortcuts import get_object_or_404, redirect
from django.views import generic
from django.contrib.auth.mixins import PermissionRequiredMixin


class BaseListView(PermissionRequiredMixin, generic.ListView):
    template_name = None
    model = None
    paginate_by = 10
    context_object_name = 'objects'
    add_text = None
    add_url = None

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.view_{table_name}']
    
    def get_queryset(self):
        queryset = super().get_queryset()

        show_record = self.request.GET.get('show_record', self.paginate_by)
        self.paginate_by = int(show_record)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta

        show_record = int(self.request.GET.get('show_record', self.paginate_by))
        current_page = int(self.request.GET.get('page', 1))
        sort_by = self.request.GET.get('sort_by', 'id')
        total_count = self.get_queryset().count()
        start_count = current_page * self.paginate_by - self.paginate_by + 1
        end_count = current_page * self.paginate_by
        
        context['objects_count'] = total_count
        context['start_count'] = start_count
        context['end_count'] = end_count if end_count <= total_count else total_count
        context['sort_by'] = sort_by
        context['show_record'] = show_record
        query_parameters = self.request.GET.copy()
        query_parameters.pop('page', None)
        context['pagination_query'] = query_parameters.urlencode()

        context['meta'] = meta
        context['add_text'] = self.add_text if not self.add_text is None else f'Add {meta.verbose_name}'
        context['add_url'] = self.add_url

        return context


class BaseDeleteView(PermissionRequiredMixin, generic.DeleteView):
    template_name = 'core/delete.html'
    model = None
    success_url = None

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.add_{table_name}']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta

        context['title'] = f'Delete {meta.verbose_name}'
        context['cancel_url'] = self.success_url
        context['meta'] = meta
        return context
    

class BaseStatusView(PermissionRequiredMixin, generic.View):
    model = None
    success_url = None
    field_name = 'is_active'

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.change_{table_name}']

    def get(self, request, *args, **kwargs):
        pk = self.kwargs.get('pk')
        instance = get_object_or_404(self.model, pk=pk)
        
        # Get field dynamically
        field_name = self.field_name or 'is_active'

        # Ensure field exists before toggling
        if hasattr(instance, field_name):
            current_value = getattr(instance, field_name)
            setattr(instance, field_name, not current_value)
            instance.save(update_fields=[field_name])
            
        return redirect(self.success_url)


class BaseCreateView(PermissionRequiredMixin, generic.CreateView):
    template_name = None
    model = None
    form_class = None
    success_url = None

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.add_{table_name}']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta

        context['title'] = f'Add New {meta.verbose_name}'
        context['cancel_url'] = self.success_url
        context['meta'] = meta
        return context
    
    def form_invalid(self, form):
        print(form.errors)
        return super().form_invalid(form)


class BaseUpdateView(PermissionRequiredMixin, generic.UpdateView):
    template_name = None
    model = None
    form_class = None
    success_url = None

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.change_{table_name}']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        meta = self.model._meta

        context['title'] = f'Update {meta.verbose_name}'
        context['cancel_url'] = self.success_url
        context['meta'] = meta
        return context
    
    
    def form_invalid(self, form):
        print(form.errors)
        return super().form_invalid(form)
    

class BaseDetailView(PermissionRequiredMixin, generic.DetailView):
    template_name = None
    model = None

    def get_permission_required(self):
        meta = self.model._meta
        app_name, table_name = meta.app_label, meta.model_name
        return [f'{app_name}.view_{table_name}']