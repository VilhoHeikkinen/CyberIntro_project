from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.db import connection
from .models import Note

# Create your views here.
@login_required
def index(request):
    search = request.GET.get('search')
    if search:
        # # Fix (3) Injection:
        # notes = Note.objects.filter(owner=request.user, title__icontains=search)
        
        query = ("SELECT * FROM noteapp_note WHERE owner_id = %s AND title LIKE '%%" + search + "%%'")
        notes = []
        with connection.cursor() as cursor:
            cursor.execute(query, [request.user.id])
            result = cursor.fetchall()
            for r in result:
                note = Note(id=r[0], title=r[1], content=r[2], owner_id=r[3])
                notes.append(note)
    else:
    notes = Note.objects.filter(owner=request.user)

    # debug
    # print(notes)
    return render(request, 'index.html', {'notes': notes})

@login_required
def addView(request):
    title = request.POST.get('title')
    content = request.POST.get('content')
    n = Note(owner=request.user, title=title, content=content)
    n.save()
    return redirect('/')

# # Fix (1) Broken access control:
# @login_required
def noteView(request, noteid):
    note = Note.objects.get(pk=noteid)
    # Fix (1) Broken access control:
    # if note.owner != request.user:
    #     return redirect('/')
    return render(request, 'noteview.html', {'note': note})

# # Fix (1) Broken access control:
# @login_required
def deleteView(request):
    # Fix (2) CSRF:
    # if request.method == 'POST':
    #     note = Note.objects.get(pk=request.POST.get('id'))
    #     # # Fix (1) Broken access control:
    #     # if note.owner == request.user:
    #     #     note.delete()
    #     note.delete()

    note = Note.objects.get(pk=request.GET.get('id'))
    # # Fix (1) Broken access control:
    # if note.owner == request.user:
    #     note.delete()
    note.delete()
    return redirect('/')
