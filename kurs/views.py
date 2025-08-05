from django.shortcuts import render, redirect
from django.db.models import Q, Count, F
from .models import Kursiyer, Kurs
from .forms import KursiyerForm

# Ana sayfa
def ana_sayfa(request):
    return render(request, 'kurs/ana_sayfa.html')

# Kayıt formu (ayrı kullanılmıyorsa silinebilir)
def kursiyer_kayit(request):
    if request.method == 'POST':
        form = KursiyerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ana_sayfa')
    else:
        form = KursiyerForm()
    return render(request, 'kurs/kursiyer_kayit.html', {'form': form})

# Kursiyer sorgulama (tarih + spor)
def kursiyer_sorgula(request):
    sonuc = None
    if request.method == 'POST':
        baslangic = request.POST.get('baslangic')
        bitis = request.POST.get('bitis')
        spor = request.POST.get('spor')
        sonuc = Kursiyer.objects.filter(
            kurs__baslangic_tarihi__gte=baslangic,
            kurs__bitis_tarihi__lte=bitis,
            kurs__spor_dali__icontains=spor
        )
    return render(request, 'kurs/kursiyer_sorgula.html', {'sonuc': sonuc})

# Kursiyer paneli (girişten sonra yönlendirilecek)
def kursiyer_panel(request, tc_no):
    try:
        kursiyer = Kursiyer.objects.get(tc_no=tc_no)
    except Kursiyer.DoesNotExist:
        return redirect('kursiyer_portal')
    return render(request, 'kurs/kursiyer_panel.html', {'kursiyer': kursiyer})

# Kursiyer giriş + kayıt (portal tasarım)
def kursiyer_portal(request):
    sonuc = None
    kurslar = Kurs.objects.annotate(
        kayit_sayisi=Count('kursiyer')
    ).filter(kayit_sayisi__lt=F('kontenjan'))

    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        # Giriş işlemi
        if form_type == 'giris':
            tc = request.POST.get('tc')
            try:
                # Başarılı giriş → panel ekranına yönlendir
                return redirect('kursiyer_panel', tc_no=tc)
            except Kursiyer.DoesNotExist:
                sonuc = "not_found"

        # Kayıt işlemi
        elif form_type == 'kayit':
            Kursiyer.objects.create(
                ad=request.POST.get('ad'),
                soyad=request.POST.get('soyad'),
                tc_no=request.POST.get('tc_no'),
                dogum_tarihi=request.POST.get('dogum_tarihi'),
                kurs_id=request.POST.get('kurs_id')
            )
            sonuc = "kayıt_ok"

    return render(request, 'kurs/kursiyer_portal.html', {'sonuc': sonuc, 'kurslar': kurslar})

def tum_kurslar(request, tc_no):
    kurslar = Kurs.objects.select_related('egitmen', 'salon').all()
    return render(request, 'kurs/tum_kurslar.html', {'kurslar': kurslar, 'tc_no': tc_no})

from .models import Egitmen

def tum_egitmenler(request, tc_no):
    egitmenler = Egitmen.objects.all()
    return render(request, 'kurs/tum_egitmenler.html', {'egitmenler': egitmenler, 'tc_no': tc_no})


from .models import Salon

def tum_salonlar(request, tc_no):
    salonlar = Salon.objects.all()
    return render(request, 'kurs/tum_salonlar.html', {'salonlar': salonlar, 'tc_no': tc_no})

from .models import Galeri

def galeri(request, tc_no):
    resimler = Galeri.objects.all()
    return render(request, 'kurs/galeri.html', {'resimler': resimler, 'tc_no': tc_no})

from .models import Egitmen

def egitmen_giris(request):
    egitmen = None
    hata = None

    if request.method == 'POST':
        kullanici_adi = request.POST.get('kullanici_adi')
        sifre = request.POST.get('sifre')

        try:
            egitmen = Egitmen.objects.get(kullanici_adi=kullanici_adi, sifre=sifre)
            return redirect('egitmen_panel', egitmen.id)
        except Egitmen.DoesNotExist:
            hata = "Kullanıcı adı veya şifre hatalı."

    return render(request, 'kurs/egitmen_giris.html', {'hata': hata})


def egitmen_panel(request, egitmen_id):
    try:
        egitmen = Egitmen.objects.get(id=egitmen_id)
    except Egitmen.DoesNotExist:
        return redirect('egitmen_giris')

    # CV yükleme işlemi
    if request.method == "POST" and 'cv' in request.FILES:
        egitmen.cv = request.FILES['cv']
        egitmen.save()

    # Eğitmenin verdiği kurslar
    kurslar = Kurs.objects.filter(egitmen=egitmen).prefetch_related('kursiyer_set')

    return render(request, 'kurs/egitmen_panel.html', {
        'egitmen': egitmen,
        'kurslar': kurslar
    })

from django.shortcuts import get_object_or_404
from .models import Egitmen

def egitmen_cv_goruntule(request, egitmen_id):
    egitmen = get_object_or_404(Egitmen, id=egitmen_id)
    return render(request, 'kurs/egitmen_cv.html', {'egitmen': egitmen})


