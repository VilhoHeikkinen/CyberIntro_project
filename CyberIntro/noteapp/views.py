from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Note

# Create your views here.
@login_required
def index(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'index.html', {'notes': notes})

@login_required
def addView(request):
    title = request.POST.get('title')
    content = request.POST.get('content')
    n = Note(owner=request.user, title=title, content=content)
    n.save()
    return redirect('/')