from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'report_type',
        'category',
        'location',
        'status',
        'created_at',
    )

    list_filter = ('report_type', 'status', 'category')
    search_fields = ('name', 'description', 'location')