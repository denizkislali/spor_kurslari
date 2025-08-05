from django import forms
from .models import Kursiyer, Kurs
from django.db.models import Count, F

class KursiyerForm(forms.ModelForm):
    class Meta:
        model = Kursiyer
        fields = ['ad', 'soyad', 'tc_no', 'dogum_tarihi', 'kurs']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['kurs'].queryset = Kurs.objects.annotate(
            kayit_sayisi=Count('kursiyer')
        ).filter(kayit_sayisi__lt=F('kontenjan'))
