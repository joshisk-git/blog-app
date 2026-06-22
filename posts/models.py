from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Post(models.Model):
    #Blog post model
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'

    )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(
        upload_to="post_images/",
        blank=True,
        null=True
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at'] #newest first

    def __str__(self):
        return self.title
    
class Comment(models.Model):
    #comment model linked to post
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    content = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['created_at']  # oldest first

    def __str__(self):
        return f"Comment by {self.author} on {self.post}"