from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Note

# Create your views here.
@login_required
def index(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'index.html', {'notes': notes})
