
from django.db import models

class Photo(models.Model):
    title = models.CharField('Название', max_length=200, blank=True, default='')
    image = models.ImageField('Оригинал', upload_to='originals/')
    thumb = models.ImageField('Сохранённая миниатюра', upload_to='thumbs/', blank=True, null=True)
    uploaded_at = models.DateTimeField('Загружено', auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']
        verbose_name = 'Фото'
        verbose_name_plural = 'Фото'

    def __str__(self):
        return self.title or self.image.name
