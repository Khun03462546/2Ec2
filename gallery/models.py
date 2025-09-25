from django.db import models

class Photo(models.Model):
    image = models.ImageField(upload_to='photos/')  # จะเก็บรูปใน media/photos/
    caption = models.CharField(max_length=255)

    def __str__(self):
        return self.caption
