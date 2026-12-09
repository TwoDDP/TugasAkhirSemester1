
from django.db import models
from django.conf import settings


class Item(models.Model):
    REPORT_TYPES = [
        ('LOST', 'Barang Hilang'),
        ('FOUND', 'Barang Ditemukan'),
    ]

    STATUS_CHOICES = [
        ('OPEN', 'Belum Selesai'),
        ('RESOLVED', 'Sudah Dikembalikan'),
    ]
    CATEGORY_CHOICES = [
        ('Elektronik', 'Elektronik'),
        ('Dokumen', 'Dokumen'),
        ('Aksesori', 'Aksesori'),
        ('Pakaian', 'Pakaian'),
        ('Tas', 'Tas'),
        ('Kunci', 'Kunci'),
        ('Lainnya', 'Lainnya'),
        ]
        
    name = models.CharField(max_length=200)
    report_type = models.CharField(max_length=10, choices=REPORT_TYPES)
    description = models.TextField()
    category = models.CharField(
    max_length=100,
    choices=CATEGORY_CHOICES
    )
    location = models.CharField(max_length=200)
    contact = models.CharField(max_length=100)
    CONTACT_CHANNELS = [
    ('whatsapp', 'WhatsApp'),
    ('line', 'LINE'),
    ('instagram', 'Instagram'),
    ]

    contact_channel = models.CharField(
    max_length=20,
    choices=CONTACT_CHANNELS,
    default='whatsapp'
    )
    reported_by = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='reported_items'
    )

    photo = models.ImageField(
        upload_to='item_photos/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    @property
    def nama_barang(self):
        return self.name

    @property
    def foto(self):
        return self.photo

    @property
    def lokasi(self):
        return self.location

    @property
    def kategori(self):
        return self.category

    @property
    def tipe(self):
        return 'dicari' if self.report_type == 'LOST' else 'ditemukan'

    @property
    def tanggal(self):
        return self.created_at

    @property
    def deskripsi(self):
        return self.description

    @property
    def kontak(self):
        return self.contact

    @property
    def is_returned(self):
        return self.status == 'RESOLVED'

    @property
    def pelapor(self):
        if self.reported_by:
            return self.reported_by.get_full_name() or self.reported_by.username
        return "Anonim"

    @property
    def kanal(self):
        return self.contact_channel

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    npm = models.CharField(max_length=20, unique=True, null=True, blank=True)
    role = models.CharField(max_length=50, blank=True)
    fakultas = models.CharField(max_length=100, blank=True)
    whatsapp = models.CharField(max_length=30, blank=True)
    line = models.CharField(max_length=100, blank=True)
    instagram = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.username

class Comment(models.Model):
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='komentar'
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    content = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def inisial(self):
        return (self.author.get_full_name() or self.author.username)[0].upper()

    @property
    def penulis(self):
        return self.author.get_full_name() or self.author.username

    @property
    def dibuat(self):
        return self.created_at

    @property
    def isi(self):
        return self.content

    def __str__(self):
        return f'Komentar oleh {self.author.username} pada {self.item.name}'

