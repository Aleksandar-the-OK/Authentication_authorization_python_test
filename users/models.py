from django.db import models


class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class User(models.Model):
    id = models.BigAutoField(primary_key=True)  # ✅ ADD THIS

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, null=True, blank=True)

    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)

    role = models.ForeignKey(Role, on_delete=models.PROTECT)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)