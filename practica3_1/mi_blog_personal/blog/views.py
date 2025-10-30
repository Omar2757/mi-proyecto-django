from urllib import request
from django.shortcuts import render


from django.shortcuts import render, get_object_or_404
from .models import Post
def detalle_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'blog/detalle_post.html', {'post': post})
# Create your views here.
