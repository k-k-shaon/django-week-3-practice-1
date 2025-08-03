from django.shortcuts import render
from datetime import datetime

# Create your views here.
def home(request):
    return (render(request, 'first_app/home.html'))
def install(request):
    return (render(request, 'first_app/install.html'))
def filtering(request):
    context = {
        'name': 'Kifayat Khan',
        'fruits': ['apple', 'banana', 'cherry'],
        'empty_value': '',
        'today': datetime.now(),
        'price': 100,
        'long_text': 'Django is amazing!',
    }
    return render(request, 'first_app/filtering.html', context)