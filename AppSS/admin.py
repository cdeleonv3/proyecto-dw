from django.contrib import admin
from .models import CustomerModel, CategoryModel, ProductModel, SaleModel, SaleItemModel, PaymentMethodModel

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'telefono', 'email', 'created_at')
    search_fields = ('nombre', 'email')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

admin.site.register(CustomerModel, CustomerAdmin)

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)
admin.site.register(CategoryModel, CategoryAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'categoria', 'created_at')
    search_fields = ('nombre',)
    list_filter = ('categoria',)
    ordering = ('-created_at',)
admin.site.register(ProductModel, ProductAdmin)

class SaleAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'fecha', 'total')
    search_fields = ('customer__nombre',)
    list_filter = ('fecha',)
    ordering = ('-fecha',)
admin.site.register(SaleModel, SaleAdmin)

class SaleItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'sale', 'product', 'cantidad', 'precio')
    search_fields = ('sale__id', 'product__nombre')
    list_filter = ('sale',)
    ordering = ('id',)
admin.site.register(SaleItemModel, SaleItemAdmin)

class PaymentMethodAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)
admin.site.register(PaymentMethodModel, PaymentMethodAdmin)
