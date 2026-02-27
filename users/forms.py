from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from users.models import User

class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if not isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-control'

class UserRegisterForm(StyleFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ('email', 'avatar', 'phone', 'country')

class UserProfileForm(StyleFormMixin, UserChangeForm):
    password = None
    class Meta:
        model = User
        fields = ('email', 'avatar', 'phone', 'country')
