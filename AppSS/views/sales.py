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
        return context
    
class SaleCreateView(CreateView):
    model = SaleModel
    fields = ['customer', 'total']
    template_name = "sales/form.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nueva Venta'
        return context

class SaleUpdateView(UpdateView):
    model = SaleModel
    fields = ['customer', 'total']
    template_name = "sales/form.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Venta'
        return context

class SaleDeleteView(DeleteView):
    model = SaleModel
    template_name = "sales/confirm_delete.html"
    success_url = reverse_lazy("sale_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Venta'
        return context