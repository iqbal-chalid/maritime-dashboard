from django.db import models


class Alert(models.Model):

    SEVERITY_CHOICES = [
        ("info", "Info"),
        ("warning", "Warning"),
        ("critical", "Critical"),
    ]

    vessel_code = models.CharField(
        max_length=50,
        blank=True,
        db_index=True,
    )

    vessel_name = models.CharField(
        max_length=200,
        blank=True,
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
    )

    title = models.CharField(
        max_length=200,
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
