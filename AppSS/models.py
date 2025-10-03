from django.db import models

class CustomerModel(models.Model):
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'customers'
        ordering = ['-created_at']
        
class CategoryModel(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'categories'
        ordering = ['nombre']

class ProductModel(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    # Agregar precio de compra
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    categoria = models.ForeignKey(CategoryModel, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'products'
        ordering = ['-created_at']

class SaleModel(models.Model):
    customer = models.ForeignKey(CustomerModel, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"Venta {self.id} - Cliente: {self.customer.nombre}"
    class Meta:
        db_table = 'sales'
        ordering = ['-fecha']

class SaleItemModel(models.Model):
    sale = models.ForeignKey(SaleModel, on_delete=models.CASCADE)
    product = models.ForeignKey(ProductModel, on_delete=models.CASCADE)
    cantidad = models.IntegerField(default=1)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return f"Item {self.id} - Venta: {self.sale.id} - Producto: {self.product.nombre}"
    class Meta:
        db_table = 'sale_items'
        ordering = ['id']

class PaymentMethodModel(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    def __str__(self):
        return self.nombre
    class Meta:
        db_table = 'payment_methods'
        ordering = ['nombre']

class PaymentModel(models.Model):
    sale = models.ForeignKey(SaleModel, on_delete=models.CASCADE)
    metodo = models.ForeignKey(PaymentMethodModel, on_delete=models.CASCADE)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Pago {self.id} - Venta: {self.sale.id} - Monto: {self.monto}"
    class Meta:
        db_table = 'payments'
        ordering = ['-fecha_pago']