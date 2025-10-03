# views.py
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import CustomerModel

class CustomerListView(ListView):
    model = CustomerModel
    template_name = "customers/list.html"
    context_object_name = "customers"
    paginate_by = 10
    ordering = ['-created_at']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Clientes'
        return context

class CustomerCreateView(CreateView):
    model = CustomerModel
    fields = ['nombre', 'telefono', 'email']
    template_name = "customers/form.html"
    success_url = reverse_lazy("customer_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Cliente'
        return context

class CustomerUpdateView(UpdateView):
    model = CustomerModel
    fields = ['nombre', 'telefono', 'email']
    template_name = "customers/form.html"
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Cliente'
        return context
    success_url = reverse_lazy("customer_list")

class CustomerDeleteView(DeleteView):
    model = CustomerModel
    template_name = "customers/confirm_delete.html"
    success_url = reverse_lazy("customer_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Cliente'
        return context
