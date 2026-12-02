from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add/', views.addView, name='add'),
    path('note/<int:noteid>', views.noteView, name='note'),
    path('delete/', views.deleteView, name='delete'),
    path('register/', views.registerView, name='register')
]