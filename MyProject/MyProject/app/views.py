# main/views.py
from django.shortcuts import render
from .forms import feedbackForm


def index(request):
    return render(request, 'app/index.html')

def catalog(request):
    return render(request, 'app/catalog.html')

def about(request):
    return render(request, 'app/about.html')

def links(request):
    return render(request, 'app/links.html')

def contact(request):
    data = None
    gender = {'1':'Мужской','2':'Женский'}
    job = {'1':'Обучаюсь',
        '2':'Обучаюсь и работаю',
        '3':'Работаю на полставки',
        '4':'Работаю полный день'}
    if request.method == 'POST':
        form = feedbackForm(request.POST)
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
        form = feedbackForm()
    return render(request,'app/contact.html',
    {
        'form':form,
        'data':data
    })
