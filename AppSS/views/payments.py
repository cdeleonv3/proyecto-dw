from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import PaymentModel

class PaymentListView(ListView):
    model = PaymentModel
    template_name = "payments/list.html"
    context_object_name = "payments"
    paginate_by = 10
    ordering = ['fecha']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Pagos'
        context['fields'] = ['id', 'monto', 'fecha', 'metodo_pago', 'cliente']
        context['model_name'] = 'payments'
        context['create_url'] = 'payment_create'
        context['update_url'] = 'payment_update'
        context['delete_url'] = 'payment_delete'
        return context
    
class PaymentCreateView(CreateView):
    model = PaymentModel
    fields = ['monto', 'fecha', 'metodo_pago', 'cliente']
    template_name = "payments/form.html"
    success_url = reverse_lazy("payment_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Pago'
        context['model_name'] = 'payments'
        context['list_url'] = 'payment_list'
        return context
    
class PaymentUpdateView(UpdateView):
    model = PaymentModel
    fields = ['monto', 'fecha', 'metodo_pago', 'cliente']
    template_name = "payments/form.html"
    success_url = reverse_lazy("payment_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Pago'
        context['model_name'] = 'payments'
        context['list_url'] = 'payment_list'
        return context
    
class PaymentDeleteView(DeleteView):
    model = PaymentModel
    template_name = "payments/confirm_delete.html"
    success_url = reverse_lazy("payment_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Pago'
        context['model_name'] = 'payments'
        context['list_url'] = 'payment_list'
        return context