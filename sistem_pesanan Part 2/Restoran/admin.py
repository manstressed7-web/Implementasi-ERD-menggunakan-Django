from django.contrib import admin
from .models import (
    Admin,
    Pelanggan,
    Restoran,
    Menu,
    Pesanan,
    Detail_Pesanan,
    Pembayaran,
    Kurir,
    Pengiriman,
)

admin.site.register(Admin)
admin.site.register(Pelanggan)
admin.site.register(Restoran)
admin.site.register(Menu)
admin.site.register(Pesanan)
admin.site.register(Detail_Pesanan)
admin.site.register(Pembayaran)
admin.site.register(Kurir)
admin.site.register(Pengiriman)