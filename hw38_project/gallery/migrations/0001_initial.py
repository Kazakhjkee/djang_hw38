
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Photo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(blank=True, default='', max_length=200, verbose_name='Название')),
                ('image', models.ImageField(upload_to='originals/', verbose_name='Оригинал')),
                ('thumb', models.ImageField(blank=True, null=True, upload_to='thumbs/', verbose_name='Сохранённая миниатюра')),
                ('uploaded_at', models.DateTimeField(auto_now_add=True, verbose_name='Загружено')),
            ],
            options={'ordering': ['-uploaded_at'], 'verbose_name': 'Фото', 'verbose_name_plural': 'Фото'},
        ),
    ]
