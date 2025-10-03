from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import CategoryModel

class CategoryListView(ListView):
    model = CategoryModel
    template_name = "generic/list.html"
    context_object_name = "object_list"
    paginate_by = 10  
    ordering = ['nombre'] 
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Categorías'
        context['fields'] = ['id', 'nombre', 'descripcion']
        context['model_name'] = 'categories'
        context['create_url'] = 'category_create'
        context['update_url'] = 'category_update'
        context['delete_url'] = 'category_delete'
        return context
    
class CategoryCreateView(CreateView):
    model = CategoryModel
    fields = ['nombre', 'descripcion']
    template_name = "generic/form.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nueva Categoría'
        context['model_name'] = 'categories'
        context['list_url'] = 'category_list'
        return context
    
class CategoryUpdateView(UpdateView):
    model = CategoryModel
    fields = ['nombre', 'descripcion']
    template_name = "generic/form.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Categoría'
        context['model_name'] = 'categories'
        context['list_url'] = 'category_list'
        return context
    
class CategoryDeleteView(DeleteView):
    model = CategoryModel
    template_name = "generic/confirm_delete.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Categoría'
        context['model_name'] = 'categories'
        context['list_url'] = 'category_list'
        return context
    