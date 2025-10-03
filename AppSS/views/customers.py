# views.py
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import CustomerModel

class CustomerListView(ListView):
    model = CustomerModel
    template_name = "generic/list.html"
    context_object_name = "customers"
    paginate_by = 10
    ordering = ['-created_at']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Clientes'
        context['fields'] = ['id', 'nombre', 'telefono', 'email', 'created_at']
        context['model_name'] = 'customers'
        context['create_url'] = 'customer_create'
        context['update_url'] = 'customer_update'
        context['delete_url'] = 'customer_delete'
        return context

class CustomerCreateView(CreateView):
    model = CustomerModel
    fields = ['nombre', 'telefono', 'email']
    template_name = "generic/form.html"
    success_url = reverse_lazy("customer_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Cliente'
        context['model_name'] = 'customers'
        context['list_url'] = 'customer_list'
        return context

class CustomerUpdateView(UpdateView):
    model = CustomerModel
    fields = ['nombre', 'telefono', 'email']
    template_name = "generic/form.html"
    success_url = reverse_lazy("customer_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Cliente'
        context['model_name'] = 'customers'
        context['list_url'] = 'customer_list'
        return context

class CustomerDeleteView(DeleteView):
    model = CustomerModel
    template_name = "generic/confirm_delete.html"
    success_url = reverse_lazy("customer_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Cliente'
        context['model_name'] = 'customers'
        context['list_url'] = 'customer_list'
        return context
