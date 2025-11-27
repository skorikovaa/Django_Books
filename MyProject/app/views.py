# main/views.py
from django.http import HttpRequest
from .forms import ContactForm
from django.shortcuts import render
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from datetime import datetime
from django.db import models
from .models import Blog
from .models import Comment # использование модели комментариев
from .forms import CommentForm # использование формы ввода комментария
from .forms import BlogForm, CommentForm  # Импорт форм
from .models import Blog, Comment, Video  # модели из models.py
from .forms import CommentForm, BlogForm, VideoForm  # формы из forms.py

def index(request):
    return render(request, 'app/index.html')

def catalog(request):
    return render(request, 'app/catalog.html')

def about(request):
    return render(request, 'app/about.html')

def links(request):
    return render(request, 'app/links.html')

def registration(request):
    return render(request, 'app/registration.html')

def login(request):
    return render(request, 'app/login.html')

def loginpartial(request):
    return render(request, 'app/loginpartial.html')

def videopost(request):
    return render(request, 'app/videopost.html')

def newsopost(request):
    return render(request, 'app/newsopost.html')
 
def contact(request):
    assert isinstance(request,HttpRequest)
    data = None
    gender = {'1':'Мужской','2':'Женский'}
    job = {'1':'Обучаюсь',
        '2':'Обучаюсь и работаю',
        '3':'Работаю на полставки',
        '4':'Работаю полный день'}
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = dict()
            data['name'] = form.cleaned_data['name']
            data['email'] = form.cleaned_data['email']
            data['gender'] = gender[form.cleaned_data['gender']]
            data['job'] = job[form.cleaned_data['job']]
            if(form.cleaned_data['notice'] == True):
                data['notice'] = 'Да'
            else:
                data['notice'] = 'Нет'
            data['message'] = form.cleaned_data['message']
            form = None
    else:
        form = ContactForm()
    return render(request,'app/contact.html',
    {
        'form':form,
        'data':data
    })


def registration(request):


    if request.method == "POST":
        regform = UserCreationForm (request.POST)
        if regform.is_valid(): #валидация полей формы
            reg_f = regform.save(commit=False) # не сохраняем автоматически данные формы
            reg_f.is_staff = False # запрещен вход в административный раздел
            reg_f.is_active = True # активный пользователь 
            reg_f.is_superuser = False # не является суперпользователем
            reg_f.date_joined = datetime.now() # дата регистрации
            reg_f.last_login = datetime.now() # дата последней авторизации
            reg_f.save() # сохраняем изменения после добавления данных

            return redirect('about') # переадресация на главную страницу после регистрации

    else:

        regform = UserCreationForm() # создание объекта формы для ввода данных нового пользователя

    assert isinstance(request, HttpRequest)
    return render(
        request,
       'app/registration.html',
       {

           'regform': regform, # передача формы в шаблон веб-страницы
           'year':datetime.now().year,
        }
)

def custom_logout(request):
    logout(request)
    return render(request, 'app/loginpartial.html')  # Показываем ваш шаблон

def blog(request):
   """Renders the blog page."""

   posts = Blog.objects.all() # запрос на выбор всех статей блога из модели

   assert isinstance(request, HttpRequest)
   return render(
       request,
       'app/blog.html',

        {

            'title':'Блог',
            'posts': posts, # передача списка статей в шаблон веб-страницы
            'year':datetime.now().year,

        }

)

def blogpost(request, parametr):

    """Renders the blogpost page."""

    assert isinstance(request, HttpRequest)
    post_1 = Blog.objects.get(id=parametr) # запрос на выбор конкретной статьи по параметру
    comments = Comment.objects.filter(post=parametr)

    if request.method == "POST": # после отправки данных формы на сервер методом POST
        form = CommentForm(request.POST)
        if form.is_valid():
            comment_f = form.save(commit=False)
            comment_f.author = request.user # добавляем (так как этого поля нет в форме) в модель Комментария (Comment) в поле автор авторизованного пользователя
            comment_f.date = datetime.now() # добавляем в модель Комментария (Comment) текущую дату
            comment_f.post = Blog.objects.get(id=parametr) # добавляем в модель Комментария (Comment) статью, для которой данный комментарий
            comment_f.save() # сохраняем изменения после добавления полей

            return redirect('blogpost', parametr=post_1.id) # переадресация на ту же страницу статьи после отправки комментария

    else:

        form = CommentForm() # создание формы для ввода комментария

    return render(

        request,

         'app/blogpost.html',

        {

             'post_1': post_1, # передача конкретной статьи в шаблон веб-страницы

             'comments': comments, # передача всех комментариев к данной статье в шаблон веб-страницы
             'form': form, # передача формы добавления комментария в шаблон веб-страницы

             'year':datetime.now().year,

        }

)

def newpost(request):
    """Renders the newpost page."""
    assert isinstance(request, HttpRequest)

    if request.method == "POST":  # после отправки формы
        blogform = BlogForm(request.POST, request.FILES)
        if blogform.is_valid():
            blog_f = blogform.save(commit=False)
            blog_f.posted = datetime.now()
            blog_f.author = request.user  # исправлено autor -> author
            blog_f.save()
            return redirect('blog')
    else:
        blogform = BlogForm()

    return render(
        request,
        'app/newpost.html',
        {
            'blogform': blogform,  # передача формы в шаблон веб-страницы
            'title': 'Добавить статью блога',
            'year': datetime.now().year,
        }
    )

def videopost(request):
    """Renders the videopost page."""
    assert isinstance(request, HttpRequest)

    if request.method == "POST":  # после отправки формы
        videoform = VideoForm(request.POST, request.FILES)
        if videoform.is_valid():
            video_f = videoform.save(commit=False)
            video_f.posted = datetime.now()
            video_f.author = request.user
            video_f.save()
            return redirect('video')  # или другой нужный вам URL
    else:
        videoform = VideoForm()

    return render(
        request,
        'app/videopost.html',
        {
            'videoform': videoform,  # передача формы в шаблон веб-страницы
            
            'year': datetime.now().year,
        }
    )