from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.db import connection
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password
from .models import Note

# Create your views here.
@login_required
def index(request):
    search = request.GET.get('search')
    if search:
        # # Fix (3) Injection:
        # notes = Note.objects.filter(owner=request.user, title__icontains=search)
        
        ### COMMENT OUT WHEN TESTING INJECTION FIX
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

def registerView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # # Fix (5) Identification and Authentication Failures
        # try:
        #     validate_password(password)
        # except ValidationError as error:
        #     return render(request, 'register.html', {'error': error.messages})
        
        # # Fix (4) Cryptographic failure
        # User.objects.create_user(username=username, password=password)
        
        user = User(username=username, password=password)
        user.password = make_password(password=password, hasher='plaintext')
        user.save()
        
        return redirect('/login')
    
    return render(request, 'register.html')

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
    # # Fix (1) Broken access control:
    # if note.owner != request.user:
    #     return redirect('/')
    return render(request, 'noteview.html', {'note': note})

# # Fix (1) Broken access control:
# @login_required
def deleteView(request):
    # # Fix (2) CSRF:
    # if request.method == 'POST':
    #     note = Note.objects.get(pk=request.POST.get('id'))
    #     # # Fix (1) Broken access control:
    #     # if note.owner == request.user:
    #     #     note.delete()
    #     note.delete()

    ### COMMENT OUT WHEN TESTING CSRF FIX
    note = Note.objects.get(pk=request.GET.get('id'))
    # # Fix (1) Broken access control:
    # if note.owner == request.user:
    #     note.delete()
    note.delete()
    ################
    
    return redirect('/')
