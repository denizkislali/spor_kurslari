from django.db import models

class Salon(models.Model):
    ad = models.CharField(max_length=100)
    konum = models.CharField(max_length=100)

    def __str__(self):
        return self.ad

class Egitmen(models.Model):
    ad = models.CharField(max_length=100)
    spor_dali = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)

    kullanici_adi = models.CharField(max_length=100, unique=True)
    sifre = models.CharField(max_length=100)
    cv = models.FileField(upload_to='cvler/', null=True, blank=True)  # ← ekledik

    def __str__(self):
        return self.ad

class Kurs(models.Model):
    ad = models.CharField(max_length=100)
    spor_dali = models.CharField(max_length=100)
    egitmen = models.ForeignKey(Egitmen, on_delete=models.CASCADE)
    salon = models.ForeignKey(Salon, on_delete=models.CASCADE)
    kontenjan = models.IntegerField()
    baslangic_tarihi = models.DateField()
    bitis_tarihi = models.DateField()

    def __str__(self):
        return f"{self.ad} ({self.spor_dali})"

    def kontenjan_doldu_mu(self):
        return self.kursiyer_set.count() >= self.kontenjan

class Kursiyer(models.Model):
    ad = models.CharField(max_length=100)
    soyad = models.CharField(max_length=100)
    tc_no = models.CharField(max_length=11, unique=True)
    dogum_tarihi = models.DateField()
    kurs = models.ForeignKey(Kurs, on_delete=models.SET_NULL, null=True, blank=True)
    onaylandi = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.ad} {self.soyad}"


from django.db import models

class Galeri(models.Model):
    baslik = models.CharField(max_length=100)
    resim = models.ImageField(upload_to='galeri/')

    def __str__(self):
        return self.baslik
from django.db import models

# Create your models here.
