from django.shortcuts import render, get_object_or_404
from .models import Product

def inicio(request):
    """Vista de la página de inicio"""
    return render(request, 'catalogo/inicio.html')

def lista_productos(request):
    """Vista del catálogo con todos los productos"""
    
    # Si no hay productos, crear los 5 productos iniciales
    if Product.objects.count() == 0:
        productos_iniciales = [
            {
                "nombre": "AMD Ryzen 7 5800X3D",
                "precio": 349.99,
                "descripcion_corta": "Procesador de 8 núcleos y 16 hilos con tecnología 3D V-Cache",
                "descripcion_completa": "Procesador revolucionario con tecnología 3D V-Cache, 96MB de caché L3, 8 núcleos, 16 hilos, 3.4GHz base y boost hasta 4.5GHz. Socket AM4, TDP 105W, compatible con placas X570, B550 y A520."
            },
            {
                "nombre": "NVIDIA GeForce RTX 4070 Ti SUPER",
                "precio": 799.99,
                "descripcion_corta": "Tarjeta gráfica con 16GB GDDR6X y Ray Tracing avanzado",
                "descripcion_completa": "GPU con arquitectura Ada Lovelace, 16GB GDDR6X, 8448 CUDA Cores, 2610MHz boost, Ray Tracing 3ra gen, DLSS 3.5, triple ventilador, 3x DisplayPort 1.4a, 1x HDMI 2.1, consumo 285W."
            },
            {
                "nombre": "Corsair Vengeance RGB DDR5 32GB",
                "precio": 159.99,
                "descripcion_corta": "Memoria DDR5 de alto rendimiento a 6000MHz",
                "descripcion_completa": "Kit 32GB (2x16GB) DDR5, 6000MHz CL30, chips Samsung B-die, disipador aluminio con RGB programable iCUE, XMP 3.0, 1.35V, timing 30-36-36-76. Compatible Intel 13th/14th Gen y AMD Ryzen 7000."
            },
            {
                "nombre": "Samsung 990 PRO 2TB NVMe SSD",
                "precio": 189.99,
                "descripcion_corta": "SSD NVMe Gen 4 con velocidades de 7,450 MB/s",
                "descripcion_completa": "SSD PCIe 4.0, 7450 MB/s lectura, 6900 MB/s escritura, controlador Samsung, V-NAND 8va gen, 1400K IOPS lectura, M.2 2280, NVMe 2.0, disipador térmico níquel, garantía 5 años, 1200 TBW."
            },
            {
                "nombre": "ASUS ROG Strix X670E-E Gaming WiFi",
                "precio": 449.99,
                "descripcion_corta": "Motherboard premium AM5 con PCIe 5.0 y DDR5",
                "descripcion_completa": "Placa AM5 para Ryzen 7000, chipset X670E, PCIe 5.0 GPU y storage, 4 slots DDR5 hasta 128GB 6400MHz+, VRM 18+2 fases, WiFi 6E, Ethernet 2.5Gb, Bluetooth 5.2, Audio SupremeFX, 4 M.2 slots, USB 3.2 Gen2x2, RGB Aura Sync."
            }
        ]
        
        for prod_data in productos_iniciales:
            Product.objects.create(**prod_data)
    
    productos = Product.objects.all()
    context = {
        'productos': productos
    }
    return render(request, 'catalogo/lista_productos.html', context)

def detalle_producto(request, pk):
    """Vista de detalle de un producto específico"""
    producto = get_object_or_404(Product, pk=pk)
    context = {
        'producto': producto
    }
    return render(request, 'catalogo/detalle_producto.html', context)