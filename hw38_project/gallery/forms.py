
from django import forms
class ImageUploadForm(forms.Form):
    title = forms.CharField(label='Название', max_length=200, required=False)
    file = forms.ImageField(label='Изображение (jpg/png/webp)')
