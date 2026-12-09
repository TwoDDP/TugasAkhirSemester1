
from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='index'),
    path('', views.item_list, name='item_list'),

    path('create/', views.item_create, name='lapor'),
    path('create/', views.item_create, name='item_create'),

    path('profile/', views.profile, name='profile'),
    path('accounts/logout/', views.logout_view, name='logout'),
    path('terima-kasih/', views.terima_kasih, name='terima_kasih'),
    path('<int:pk>/', views.item_detail, name='detail'),
    path('<int:pk>/komentar/', views.tambah_komentar, name='tambah_komentar'),
    path('<int:pk>/', views.item_detail, name='item_detail'),

    path('<int:pk>/resolve/', views.item_resolve, name='item_resolve'),
    path('<int:pk>/resolve/', views.item_resolve, name='tandai_kembali'),
    path('<int:pk>/edit/', views.item_update, name='item_update'),
    path('<int:pk>/delete/', views.item_delete, name='item_delete'),


]
