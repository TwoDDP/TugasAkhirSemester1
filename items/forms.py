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
            'contact_channel',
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
            'contact_channel': forms.Select(),
            'contact': forms.TextInput(attrs={
                'placeholder': 'Nomor WhatsApp atau kontak'
            }),
            'photo': forms.ClearableFileInput(),
            
        }
    def __init__(self, data=None, files=None, *args, **kwargs):
        if data is not None:
            data = data.copy()

            aliases = {
                'nama_barang': 'name',
                'lokasi': 'location',
                'kategori': 'category',
                'deskripsi': 'description',
                'kontak': 'contact',
                'kanal': 'contact_channel',
            }

            for old, new in aliases.items():
                if old in data:
                    data[new] = data[old]

            if 'tipe' in data:
                data['report_type'] = (
                    'LOST' if data['tipe'] == 'dicari' else 'FOUND'
                )

        if files is not None:
            files = files.copy()

            if 'foto' in files:
                files['photo'] = files['foto']
            elif 'image' in files:
                files['photo'] = files['image']

        super().__init__(data, files, *args, **kwargs)
        self.fields['kategori'] = self.fields['category']