from email import utils
from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from django.db import models
from .models import Comment
from .models import Blog
from .models import Video

class ContactForm(forms.Form):
    name = forms.CharField(label='Ваше имя', min_length=2, max_length=100, widget=forms.TextInput(attrs={'class': 'w-100'}))
    email = forms.EmailField(label='Ваш e-mail', min_length=5, widget=forms.TextInput(attrs={'class': 'w-100'}))
    gender = forms.ChoiceField(label='Ваш пол', choices=[
        ('1', 'Мужской'),
        ('2', 'Женский')
    ],
        widget= forms.RadioSelect, initial=1)
    job = forms.ChoiceField(label='Тип занятости', choices=[
        ('1','Обучаюсь'),
        ('2','Обучаюсь и работаю'),
        ('3','Работаю на полставки'),
        ('4','Не работаю'),
    ],
        initial=1)
    notice = forms.BooleanField(label='Получать новости о разработке сайта', required=False)
    message = forms.CharField(label='Чтобы вы улучшили в работе сайта',
                              widget=forms.Textarea(attrs={
                                  'rows':5,
                                  'cols':50,
                                  'class': 'w-100',
                              }))

class BootstrapAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        max_length=254,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Имя пользователя'
        })
    )
    
    password = forms.CharField(  
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control', 
            'placeholder': 'Пароль'
        })
    )

    class CustomRegistrationForm(UserCreationForm):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
        # Добавляем Bootstrap классы ко всем полям
            for field_name, field in self.fields.items():
                field.widget.attrs['class'] = 'form-control'
                field.widget.attrs['placeholder'] = f'Введите {field.label.lower()}'
                                   
    class LoginForm(forms.Form):
        username = forms.CharField(
            widget=forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите имя пользователя',
                'required': 'true'
        })
    )
        password = forms.CharField(
            widget=forms.PasswordInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Введите ваш пароль',
                'required': 'true'
        })
    )

class CommentForm (forms.ModelForm):

    class Meta:

        model = Comment # используемая модель
        fields = ('text',) # требуется заполнить только поле text
        labels = {'text': "Комментарий"} # метка к полю формы text


class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog  # используемая модель
        fields = ('title', 'description', 'content', 'image')  # указываем поля
        labels = {
            'title': "Заголовок", 
            'description': "Краткое содержание", 
            'content': "Полное содержание", 
            'image': "Картинка"
        }  # метки полей


class VideoForm(forms.ModelForm):
    class Meta:
        model = Video
        fields = ('title', 'description', 'video_file')
        labels = {
            'title': "Заголовок видео",
            'description': "Описание видео", 
            'video_file': "Видео файл"
        }