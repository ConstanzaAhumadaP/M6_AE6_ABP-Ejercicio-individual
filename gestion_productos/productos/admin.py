from django.contrib import admin
from .models import Producto

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'creado_en')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('creado_en',)
    readonly_fields = ('creado_en',)
    ordering = ('-creado_en',)
    fieldsets = (
        (None, {'fields': ('nombre', 'descripcion')}),
        ('Inventario y precio', {'fields': ('precio', 'stock')}),
        ('Metadatos', {'fields': ('creado_en',)}),
    )

    def has_delete_permission(self, request, obj=None):
        # Solo los usuarios con permiso 'delete_producto' podrán borrar desde admin
        return request.user.has_perm('store.delete_producto')
