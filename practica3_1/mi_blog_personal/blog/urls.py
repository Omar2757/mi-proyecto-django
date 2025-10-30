from django.urls import path
from . import views
urlpatterns = [
    path('posts/<int:post_id>/', views.detalle_post, name='detalle_post'),
]