from django.urls import path
from blog import views

urlpatterns = [
    path('posts/', views.listar_posts, name='listar_posts'),
]