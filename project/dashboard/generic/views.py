from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView


class URLNamesMixin:
    
    model = None
    
    @property
    def model_name_lower(self):
        if self.model:
            return self.model._meta.model_name.lower()
        return ""
    
    def get_list_url_name(self):
        return f"dashboard:dashboard_{self.model_name_lower}_list"
    
    def get_add_url_name(self):
        return f"dashboard:dashboard_{self.model_name_lower}_add"
    
    def get_edit_url_name(self):
        return f"dashboard:dashboard_{self.model_name_lower}_edit"
    
    def get_delete_url_name(self):
        return f"dashboard:dashboard_{self.model_name_lower}_delete"


class SearchOrderMixin:
    search_fields = ()
    order_fields = None
    
    def get_queryset(self):
        qs = super().get_queryset()
        # Search
        search_query = (self.request.GET.get("search") or "").strip()
        if search_query and self.search_fields:
            flt = Q()
            for f in self.search_fields:
                flt |= Q(**{f"{f}__icontains": search_query})
            qs = qs.filter(flt)
        # Ordering
        if self.order_fields:
            qs = qs.order_by(*self.order_fields)
        return qs


class BaseListView(LoginRequiredMixin, URLNamesMixin, SearchOrderMixin, ListView):
    template_name = "dashboard/generic_list.html"
    paginate_by = 10
    context_object_name = "items"
    table_columns = []
    
    def get_context_data(self, **kwargs):
        if not hasattr(self, "object_list"):
            self.object_list = self.get_queryset()
        
        ctx = super().get_context_data(**kwargs)
        page_obj = ctx.get("page_obj")
        
        ctx["items"] = page_obj if page_obj else ctx.get("object_list", [])
        ctx["search_query"] = (self.request.GET.get("search") or "").strip()
        
        meta = self.model._meta
        ctx.setdefault("model_name", meta.verbose_name.title())
        ctx.setdefault("model_name_plural", meta.verbose_name_plural.title())
        ctx.setdefault("page_title", meta.verbose_name_plural.title())
        ctx.setdefault("page_description", f"Manage your {meta.verbose_name_plural}")
        ctx.setdefault("search_placeholder", f"Search {meta.verbose_name_plural.lower()}...")
        ctx.setdefault("empty_message", f"No {meta.verbose_name_plural.lower()} found.")
        
        ctx["list_url_name"] = self.get_list_url_name()
        ctx["add_url_name"] = self.get_add_url_name()
        ctx["edit_url_name"] = self.get_edit_url_name()
        ctx["delete_url_name"] = self.get_delete_url_name()
        
        total = page_obj.paginator.count if page_obj else self.get_queryset().count()
        ctx["total_items"] = total
        
        ctx["table_columns"] = self.table_columns
        
        return ctx


class BaseCreateView(LoginRequiredMixin, URLNamesMixin, CreateView):
    template_name = "dashboard/generic_form.html"
    success_message = None
    
    def get_success_url(self):
        return reverse_lazy(self.get_list_url_name())
    
    def form_valid(self, form):
        response = super().form_valid(form)
        msg = self.success_message or f"{self.model._meta.verbose_name.title()} created successfully!"
        messages.success(self.request, msg)
        return response
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        meta = self.model._meta
        ctx.setdefault("model_name", meta.verbose_name.title())
        ctx.setdefault("model_name_plural", meta.verbose_name_plural.title())
        ctx.setdefault("form_description", f"Fill in the details below to create a new {meta.verbose_name.lower()}.")
        ctx["list_url_name"] = self.get_list_url_name()
        ctx["instance"] = None
        ctx["action"] = "Create"
        return ctx


class BaseUpdateView(LoginRequiredMixin, URLNamesMixin, UpdateView):
    template_name = "dashboard/generic_form.html"
    success_message = None
    
    def get_success_url(self):
        return reverse_lazy(self.get_list_url_name())
    
    def form_valid(self, form):
        response = super().form_valid(form)
        msg = self.success_message or f"{self.model._meta.verbose_name.title()} updated successfully!"
        messages.success(self.request, msg)
        return response
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        meta = self.model._meta
        ctx.setdefault("model_name", meta.verbose_name.title())
        ctx.setdefault("model_name_plural", meta.verbose_name_plural.title())
        ctx.setdefault("form_description", f"Update the details below for this {meta.verbose_name.lower()}.")
        ctx["list_url_name"] = self.get_list_url_name()
        ctx["instance"] = self.object
        ctx["action"] = "Edit"
        return ctx


class BaseDeleteView(LoginRequiredMixin, URLNamesMixin, DeleteView):
    template_name = "dashboard/generic_delete.html"
    success_message = None
    
    def get_success_url(self):
        return reverse_lazy(self.get_list_url_name())
    
    def form_valid(self, form):
        msg = self.success_message or f"{self.model._meta.verbose_name.title()} deleted successfully!"
        messages.success(self.request, msg)
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        meta = self.model._meta
        ctx.setdefault("model_name", meta.verbose_name.title())
        ctx.setdefault("model_name_plural", meta.verbose_name_plural.title())
        ctx["list_url_name"] = self.get_list_url_name()
        return ctx
