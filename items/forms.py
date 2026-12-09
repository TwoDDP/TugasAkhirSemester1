from django import forms
from .models import Item


class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = [
            'name',
            'report_type',
            'description',
            'category',
            'location',
            'contact',
            'photo',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nama barang'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Deskripsikan barang...',
                'rows': 4
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Lokasi kehilangan/penemuan'
            }),
            'contact': forms.TextInput(attrs={
                'placeholder': 'Nomor WhatsApp atau kontak'
            }),
            'photo': forms.ClearableFileInput(),
        }