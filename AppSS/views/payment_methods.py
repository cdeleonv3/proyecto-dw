from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import PaymentMethodModel

class PaymentMethodListView(ListView):
    model = PaymentMethodModel
    template_name = "payment_methods/list.html"
    context_object_name = "payment_methods"
    paginate_by = 10
    ordering = ['nombre']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Métodos de Pago'
        context['fields'] = ['id', 'nombre']
        context['model_name'] = 'payment_methods'
        context['create_url'] = 'payment_method_create'
        context['update_url'] = 'payment_method_update'
        context['delete_url'] = 'payment_method_delete'
        return context
    
class PaymentMethodCreateView(CreateView):
    model = PaymentMethodModel
    fields = ['nombre']
    template_name = "payment_methods/form.html"
    success_url = reverse_lazy("payment_method_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Método de Pago'
        context['model_name'] = 'payment_methods'
        context['list_url'] = 'payment_method_list'
        return context
    
class PaymentMethodUpdateView(UpdateView):
    model = PaymentMethodModel
    fields = ['nombre']
    template_name = "payment_methods/form.html"
    success_url = reverse_lazy("payment_method_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Método de Pago'
        context['model_name'] = 'payment_methods'
        context['list_url'] = 'payment_method_list'
        return context
    
class PaymentMethodDeleteView(DeleteView):
    model = PaymentMethodModel
    template_name = "payment_methods/confirm_delete.html"
    success_url = reverse_lazy("payment_method_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Método de Pago'
        context['model_name'] = 'payment_methods'
        context['list_url'] = 'payment_method_list'
        return context