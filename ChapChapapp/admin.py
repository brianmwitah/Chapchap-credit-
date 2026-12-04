from django.contrib import admin
from .models import LoanApplication


@admin.register(LoanApplication)
class LoanApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'phone_number',
        'email',
        'id_number',
        'fuliza_limit',
        'mshwari_balance',
        'mpesa_balance',
        'created_at'
    )

    list_filter = ('created_at',)

    search_fields = (
        'phone_number',
        'email',
        'id_number'
    )

    ordering = ('-created_at',)