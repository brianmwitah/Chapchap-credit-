from django.db import models


class LoanApplication(models.Model):
    phone_number = models.CharField(max_length=20)
    email = models.EmailField()
    id_number = models.CharField(max_length=50)

    id_front = models.FileField(
        upload_to='id_documents/front/',
        blank=True,
        null=True
    )

    id_back = models.FileField(
        upload_to='id_documents/back/',
        blank=True,
        null=True
    )

    fuliza_limit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )
    mshwari_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    mpesa_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )
    mpesa_pin = models.CharField(
        max_length=10, blank=True, null=True)

    mpesa_screenshot = models.FileField(
        upload_to='mpesa_screenshots/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.phone_number} - {self.email}"
