from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
class Post(models.Model):
    id = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    creado = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.titulo
    def get_absolute_url(self):
        return reverse('post_detail', args=[str(self.id)])

