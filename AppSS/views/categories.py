from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from ..models import CategoryModel

class CategoryListView(ListView):
    model = CategoryModel
    template_name = "categories/list.html"
    context_object_name = "categories"
    paginate_by = 10  
    ordering = ['nombre'] 
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Lista de Categorías'
        return context
    
class CategoryCreateView(CreateView):
    model = CategoryModel
    fields = ['nombre', 'descripcion']
    template_name = "categories/form.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Crear Nueva Categoría'
        return context
    
class CategoryUpdateView(UpdateView):
    model = CategoryModel
    fields = ['nombre', 'descripcion']
    template_name = "categories/form.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Actualizar Categoría'
        return context
    
class CategoryDeleteView(DeleteView):
    model = CategoryModel
    template_name = "categories/confirm_delete.html"
    success_url = reverse_lazy("category_list")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Eliminar Categoría'
        return context
    