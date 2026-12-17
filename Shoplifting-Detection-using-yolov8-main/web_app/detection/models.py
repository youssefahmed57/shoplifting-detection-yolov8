from django.db import models

class VideoUpload(models.Model):
    title = models.CharField(max_length=100, blank=True)
    original_video = models.FileField(upload_to='videos/')
    processed_video = models.FileField(upload_to='processed/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default='pending') # pending, processing, completed, error

    def __str__(self):
        return f"Video {self.id} - {self.created_at}"
