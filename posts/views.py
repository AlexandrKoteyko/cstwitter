from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Comment

def post_list(request):
    posts = Post.objects.filter(is_pinned=False).order_by('-created_at')
    pinned_posts = Post.objects.filter(is_pinned=True)
    return render(request, 'posts.html', {
        'posts': posts,
        'pinned_posts': pinned_posts
    })

@login_required
def create_post(request):
    if request.method == 'POST':
        # Логика создания поста
        pass
    return render(request, 'posts/create.html')


#ну это нельзя трогать