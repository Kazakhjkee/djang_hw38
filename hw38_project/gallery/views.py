
import os
from io import BytesIO
from PIL import Image
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.files.base import ContentFile
from .forms import ImageUploadForm
from .models import Photo

def _ensure_dirs():
    os.makedirs(settings.MEDIA_ROOT / 'originals', exist_ok=True)
    os.makedirs(settings.MEDIA_ROOT / 'thumbs', exist_ok=True)

def home(request):
    photos = Photo.objects.all()
    return render(request, 'home.html', {'photos': photos})

def upload_image(request):
    _ensure_dirs()
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            up = request.FILES['file']
            name = up.name
            ext = os.path.splitext(name)[1].lower()
            if ext not in ['.jpg', '.jpeg', '.png', '.webp']:
                messages.error(request, 'Поддерживаются jpg/jpeg/png/webp')
                return redirect('upload')

            original_rel = os.path.join('originals', name)
            original_abs = settings.MEDIA_ROOT / original_rel
            with open(original_abs, 'wb') as dest:
                for chunk in up.chunks():
                    dest.write(chunk)

            photo = Photo(title=form.cleaned_data.get('title', ''))
            photo.image.name = original_rel

            up.seek(0)
            im = Image.open(up).convert('RGB')
            im.thumbnail((400, 400))
            buf = BytesIO()
            im.save(buf, format='JPEG', quality=85)
            thumb_bytes = buf.getvalue()
            thumb_name = os.path.splitext(name)[0] + '_thumb.jpg'
            photo.thumb.save(os.path.join('thumbs', thumb_name), ContentFile(thumb_bytes), save=False)

            photo.save()
            messages.success(request, 'Изображение загружено, миниатюра сохранена.')
            return redirect('home')
    else:
        form = ImageUploadForm()
    return render(request, 'upload.html', {'form': form})

def delete_photo(request, pk: int):
    p = get_object_or_404(Photo, pk=pk)
    if p.image:
        try:
            p.image.delete(save=False)
        except Exception:
            pass
    if p.thumb:
        try:
            p.thumb.delete(save=False)
        except Exception:
            pass
    p.delete()
    messages.success(request, 'Удалено.')
    return redirect('home')
