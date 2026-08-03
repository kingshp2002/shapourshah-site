from django import forms
from .models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item

        exclude = ['user_name']
        widgets = {
            'item_name': forms.TextInput(attrs={'class': 'form-control'}),
            'item_desc': forms.TextInput(attrs={'class': 'form-control'}),
            'item_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'item_image': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
        }
