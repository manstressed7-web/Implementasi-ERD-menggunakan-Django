from django.db import models


class Admin(models.Model):
    id_admin = models.AutoField(primary_key=True)
    nama_admin = models.CharField(max_length=100)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.nama_admin


class Pelanggan(models.Model):
    id_pelanggan = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    alamat = models.TextField()
    no_hp = models.CharField(max_length=20)
    email = models.EmailField()
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.nama


class Restoran(models.Model):
    id_restoran = models.AutoField(primary_key=True)
    nama_restoran = models.CharField(max_length=100)
    alamat = models.TextField()
    no_hp = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return self.nama_restoran


class Menu(models.Model):
    id_menu = models.AutoField(primary_key=True)
    restoran = models.ForeignKey(
        Restoran,
        on_delete=models.CASCADE
    )
    nama_menu = models.CharField(max_length=100)
    harga = models.DecimalField(max_digits=10, decimal_places=2)
    stok = models.IntegerField()
    deskripsi = models.TextField()

    def __str__(self):
        return self.nama_menu


class Pesanan(models.Model):
    id_pesanan = models.AutoField(primary_key=True)
    pelanggan = models.ForeignKey(
        Pelanggan,
        on_delete=models.CASCADE
    )
    tanggal_pesanan = models.DateField()
    total_harga = models.DecimalField(max_digits=12, decimal_places=2)
    status_pesanan = models.CharField(max_length=50)

    def __str__(self):
        return f"Pesanan {self.id_pesanan}"


class Detail_Pesanan(models.Model):
    id_detail = models.AutoField(primary_key=True)
    pesanan = models.ForeignKey(
        Pesanan,
        on_delete=models.CASCADE
    )
    menu = models.ForeignKey(
        Menu,
        on_delete=models.CASCADE
    )
    jumlah = models.IntegerField()
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"Detail {self.id_detail}"


class Pembayaran(models.Model):
    id_pembayaran = models.AutoField(primary_key=True)
    pesanan = models.ForeignKey(
        Pesanan,
        on_delete=models.CASCADE
    )
    tanggal_bayar = models.DateField()
    metode_bayar = models.CharField(max_length=50)
    jumlah_bayar = models.DecimalField(max_digits=12, decimal_places=2)
    status_pembayaran = models.CharField(max_length=50)

    def __str__(self):
        return f"Pembayaran {self.id_pembayaran}"


class Kurir(models.Model):
    id_kurir = models.AutoField(primary_key=True)
    nama_kurir = models.CharField(max_length=100)
    no_hp = models.CharField(max_length=20)

    def __str__(self):
        return self.nama_kurir


class Pengiriman(models.Model):
    id_pengiriman = models.AutoField(primary_key=True)
    pesanan = models.ForeignKey(
        Pesanan,
        on_delete=models.CASCADE
    )
    kurir = models.ForeignKey(
        Kurir,
        on_delete=models.CASCADE
    )
    alamat_tujuan = models.TextField()
    status_pengiriman = models.CharField(max_length=50)
    tanggal_kirim = models.DateField()

    def __str__(self):
        return f"Pengiriman {self.id_pengiriman}"