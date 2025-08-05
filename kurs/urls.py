from django.urls import path
from . import views

urlpatterns = [
    path('', views.ana_sayfa, name='ana_sayfa'),
    path('kayit/', views.kursiyer_kayit, name='kursiyer_kayit'),
    path('sorgula/', views.kursiyer_sorgula, name='kursiyer_sorgula'),
    #path('giris/', views.kursiyer_giris, name='kursiyer_giris'),
    path('kursiyer/', views.kursiyer_portal, name='kursiyer_portal'),
    path('panel/<str:tc_no>/', views.kursiyer_panel, name='kursiyer_panel'),
    path('kurslar/<str:tc_no>/', views.tum_kurslar, name='tum_kurslar'),
    path('egitmenler/<str:tc_no>/', views.tum_egitmenler, name='tum_egitmenler'),
    path('salonlar/<str:tc_no>/', views.tum_salonlar, name='tum_salonlar'),
    path('galeri/<str:tc_no>/', views.galeri, name='galeri'),
    path('egitmen/', views.egitmen_giris, name='egitmen_giris'),
    path('egitmen/panel/<int:egitmen_id>/', views.egitmen_panel, name='egitmen_panel'),
    path('egitmen/cv/<int:egitmen_id>/', views.egitmen_cv_goruntule, name='egitmen_cv_goruntule'),





]
