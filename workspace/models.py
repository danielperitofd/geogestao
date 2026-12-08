from django.conf import settings
from django.db import models
class Workspace(models.Model):
    owner = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='geo_workspace')
    data = models.JSONField(default=dict)
    updated_at = models.DateTimeField(auto_now=True)
