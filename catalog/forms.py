import os

from django import forms
from django.core.files.uploadedfile import UploadedFile

from catalog.models import Product

FORBIDDEN_WORDS = [
    'казино',
    'криптовалюта',
    'крипта',
    'биржа',
    'дешево',
    'бесплатно',
    'обман',
    'полиция',
    'радар',
]

MAX_IMAGE_SIZE = 5 * 1024 * 1024
ALLOWED_IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png')


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('name', 'description', 'image', 'category', 'price')
        labels = {
            'name': 'Наименование',
            'description': 'Описание',
            'image': 'Изображение',
            'category': 'Категория',
            'price': 'Цена',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs.setdefault('class', 'form-check-input')
            elif isinstance(widget, forms.Select):
                widget.attrs.setdefault('class', 'form-select')
            elif isinstance(widget, forms.ClearableFileInput):
                widget.attrs.setdefault('class', 'form-control')
            elif isinstance(widget, forms.NumberInput):
                widget.attrs.setdefault('class', 'form-control')
                widget.attrs.setdefault('step', '0.01')
            elif isinstance(widget, forms.Textarea):
                widget.attrs.setdefault('class', 'form-control')
                widget.attrs.setdefault('rows', 4)
            elif isinstance(widget, forms.TextInput):
                widget.attrs.setdefault('class', 'form-control')

            if self.is_bound and name in self.errors:
                css_class = widget.attrs.get('class', '')
                widget.attrs['class'] = f'{css_class} is-invalid'.strip()

    def _validate_forbidden_words(self, value, field_label):
        if not value:
            return value
        lower_value = value.lower()
        for word in FORBIDDEN_WORDS:
            if word in lower_value:
                raise forms.ValidationError(
                    f'В поле «{field_label}» обнаружено запрещённое слово «{word}». '
                    f'Пожалуйста, измените текст и попробуйте снова.'
                )
        return value

    def clean_name(self):
        name = self.cleaned_data.get('name')
        return self._validate_forbidden_words(name, self.fields['name'].label)

    def clean_description(self):
        description = self.cleaned_data.get('description')
        return self._validate_forbidden_words(description, self.fields['description'].label)

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError(
                'Цена продукта не может быть отрицательной. Укажите ноль или положительное значение.'
            )
        return price

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if not image or not isinstance(image, UploadedFile):
            return image

        if image.size > MAX_IMAGE_SIZE:
            raise forms.ValidationError(
                'Размер файла не должен превышать 5 МБ. Загрузите изображение меньшего размера.'
            )

        extension = os.path.splitext(image.name)[1].lower()
        if extension not in ALLOWED_IMAGE_EXTENSIONS:
            raise forms.ValidationError(
                'Недопустимый формат файла. Разрешены только изображения JPEG и PNG.'
            )

        return image
