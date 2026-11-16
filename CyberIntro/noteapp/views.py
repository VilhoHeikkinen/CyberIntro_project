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

# @login_required
def noteView(request, noteid):
    note = Note.objects.get(pk=noteid)
    # if note.owner != request.user:
    #     return redirect('/')
    return render(request, 'noteview.html', {'note': note})

# @login_required
def deleteView(request):
    note = Note.objects.get(pk=request.POST.get('id'))
    # if note.owner == request.user:
    #     note.delete()
    note.delete()
    return redirect('/')
