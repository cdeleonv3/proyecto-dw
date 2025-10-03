from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import SaleModel

# TODO: Agregar en vistas el listado de saleItems asociados a una venta el total de la venta sumando los precios de los items y la cantidad de items vendidos

class SaleListView(ListView):
    model = SaleModel
    template_name = "sales/list.html"
    context_object_name = "sales"
    paginate_by = 10
    ordering = ['-fecha']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Ventas'
        context['fields'] = ['id', 'customer', 'fecha', 'total']
        context['model_name'] = 'sales'
        context['create_url'] = 'sale_create'
        context['update_url'] = 'sale_update'
        context['delete_url'] = 'sale_delete'
        return context
    
class SaleCreateView(CreateView):
    model = SaleModel
    fields = ['customer', 'total']
    template_name = "sales/form.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nueva Venta'
        context['model_name'] = 'sales'
        context['list_url'] = 'sale_list'
        return context

class SaleUpdateView(UpdateView):
    model = SaleModel
    fields = ['customer', 'total']
    template_name = "sales/form.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Venta'
        context['model_name'] = 'sales'
        context['list_url'] = 'sale_list'
        return context

class SaleDeleteView(DeleteView):
    model = SaleModel
    template_name = "sales/confirm_delete.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Venta'
        context['model_name'] = 'sales'
        context['list_url'] = 'sale_list'
        return context