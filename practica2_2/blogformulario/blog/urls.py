# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # The empty path '' now maps to the 'crear_post' view
    path('', views.crear_post, name='crear_post'), 
    
    # You can keep the old 'crear/' path as a nice-to-have, but it's redundant now
    # path('crear/', views.crear_post, name='crear_post'), 
    
    path('exito/', views.post_exito, name='post_exito'),
]