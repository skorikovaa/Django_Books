#main/urls.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.urls import path
from . import views
from datetime import datetime
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from app import forms, views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns


urlpatterns = [
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name = 'catalog'),
    path('about/', views.about, name='about'),
    path('links/', views.links, name='links'),
    path('contact/', views.contact, name='contact'),
    path('registration/', views.registration, name='registration'),
    path('blog/', views.blog, name = 'blog'),
    path('blogpost/<int:parametr>/', views.blogpost, name='blogpost'),
    path('loginpartial/', views.loginpartial, name='loginpartial'),
    path('newpost/', views.newpost, name='newpost'),
    path('videopost/', views.videopost, name='videopost'),
    

    path('login/',
         LoginView.as_view
          (
              template_name='app/login.html',
              authentication_form=forms.BootstrapAuthenticationForm,
              extra_context=
              {
                  'title': 'Авторизоваться',
                  'year' : datetime.now().year,
              }
          ),
          name='login'),
    path('logout/', views.custom_logout, name='logout'),
]

# Добавляем обработку медиа файлов
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# Добавляем обработку статических файлов
urlpatterns += staticfiles_urlpatterns()