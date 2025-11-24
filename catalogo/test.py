from django.test import TestCase
from .models import Product

class ProductTestCase(TestCase):
    def setUp(self):
        Product.objects.create(
            nombre="Producto Test",
            precio=99.99,
            descripcion_corta="Descripción corta",
            descripcion_completa="Descripción completa del producto"
        )
    
    def test_producto_creado(self):
        producto = Product.objects.get(nombre="Producto Test")
        self.assertEqual(producto.precio, 99.99)