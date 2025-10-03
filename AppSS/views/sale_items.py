from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import SaleItemModel

class SaleItemListView(ListView):
    model = SaleItemModel
    template_name = "sale_items/list.html"
    context_object_name = "sale_items"
    paginate_by = 10
    ordering = ['id']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Items de Venta'
        context['fields'] = ['id', 'sale', 'product', 'cantidad', 'precio']
        context['model_name'] = 'sale_items'
        context['create_url'] = 'sale_item_create'
        context['update_url'] = 'sale_item_update'
        context['delete_url'] = 'sale_item_delete'
        return context
    
class SaleItemCreateView(CreateView):
    model = SaleItemModel
    fields = ['sale', 'product', 'cantidad', 'precio']
    template_name = "sale_items/form.html"
    success_url = reverse_lazy("sale_item_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Item de Venta'
        context['model_name'] = 'sale_items'
        context['list_url'] = 'sale_item_list'
        return context
    
class SaleItemUpdateView(UpdateView):
    model = SaleItemModel
    fields = ['sale', 'product', 'cantidad', 'precio']
    template_name = "sale_items/form.html"
    success_url = reverse_lazy("sale_item_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Item de Venta'
        context['model_name'] = 'sale_items'
        context['list_url'] = 'sale_item_list'
        return context
    
class SaleItemDeleteView(DeleteView):
    model = SaleItemModel
    template_name = "sale_items/confirm_delete.html"
    success_url = reverse_lazy("sale_item_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Item de Venta'
        context['model_name'] = 'sale_items'
        context['list_url'] = 'sale_item_list'
        return context