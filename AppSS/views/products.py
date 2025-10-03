from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import ProductModel

class ProductListView(ListView):
    model = ProductModel
    template_name = "products/list.html"
    context_object_name = "products"
    paginate_by = 10 
    ordering = ['-created_at']
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Productos'
        context['fields'] = ['id', 'nombre', 'descripcion', 'precio', 'categoria']
        context['model_name'] = 'products'
        context['create_url'] = 'product_create'
        context['update_url'] = 'product_update'
        context['delete_url'] = 'product_delete'
        return context
    
class ProductCreateView(CreateView):
    model = ProductModel
    fields = ['nombre', 'descripcion', 'precio', 'categoria']
    template_name = "products/form.html"
    success_url = reverse_lazy("product_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nuevo Producto'
        context['model_name'] = 'products'
        context['list_url'] = 'product_list'
        return context
    
class ProductUpdateView(UpdateView):
    model = ProductModel
    fields = ['nombre', 'descripcion', 'precio', 'categoria']
    template_name = "products/form.html"
    success_url = reverse_lazy("product_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Producto'
        context['model_name'] = 'products'
        context['list_url'] = 'product_list'
        return context
    
class ProductDeleteView(DeleteView):
    model = ProductModel
    template_name = "products/confirm_delete.html"
    success_url = reverse_lazy("product_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Producto'
        context['model_name'] = 'products'
        context['list_url'] = 'product_list'
        return context