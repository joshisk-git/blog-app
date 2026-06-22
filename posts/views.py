from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Post, Comment


# ── HOME — list all posts ──
def home(request):
    posts = Post.objects.filter(is_published=True)
    return render(request, 'posts/home.html', {'posts': posts})


# ── POST DETAIL — single post + comments ──
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'Please login to comment.')
            return redirect('login')

        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )
            messages.success(request, 'Comment added!')
            return redirect('post_detail', pk=pk)

    return render(request, 'posts/post_detail.html', {
        'post': post,
        'comments': comments
    })


# ── CREATE POST ──
@login_required
def post_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.FILES.get('image')

        if title and content:
            post = Post.objects.create(
                title=title,
                content=content,
                author=request.user,
                image=image
            )
            messages.success(request, 'Post created successfully!')
            return redirect('post_detail', pk=post.pk)

    return render(request, 'posts/post_form.html', {'action': 'Create'})


# ── EDIT POST ──
@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)

    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        if request.FILES.get('image'):
            post.image = request.FILES.get('image')
        post.save()
        messages.success(request, 'Post updated!')
        return redirect('post_detail', pk=post.pk)

    return render(request, 'posts/post_form.html', {
        'post': post,
        'action': 'Edit'
    })


# ── DELETE POST ──
@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted!')
        return redirect('home')
    return render(request, 'posts/post_confirm_delete.html', {'post': post})


# ── REGISTER ──
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email')

        if password1 != password2:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            password=password1,
            email=email
        )
        login(request, user)
        messages.success(request, f'Welcome {username}!')
        return redirect('home')

    return render(request, 'posts/register.html')


# ── LOGIN ──
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request, f'Welcome back {username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password!')

    return render(request, 'posts/login.html')


# ── LOGOUT ──
@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')