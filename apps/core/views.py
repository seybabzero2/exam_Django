from django.shortcuts import render, redirect
from .models import News, Post, Metric
from django.contrib.auth.decorators import login_required  

def welcome_view(request):
    return render(request, 'core/welcome.html')
@login_required(login_url='login')
def news_page(request):
    if request.method == 'POST' and request.user.is_staff:
        News.objects.create(
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            image=request.FILES.get('image')
        )
        return redirect('news_page')
    
    news_list = News.objects.all().order_by('-created_at')
    return render(request, 'core/news_page.html', {'news_list': news_list})
@login_required(login_url='login')
def posts_page(request):
    if request.method == 'POST':
        Post.objects.create(
            title=request.POST.get('title'),
            body=request.POST.get('body'),
            author=request.user.username, 
            image=request.FILES.get('image') 
        )
        return redirect('posts_page')
        
    posts_list = Post.objects.all().order_by('-created_at')
    return render(request, 'core/posts_page.html', {'posts_list': posts_list})

@login_required(login_url='login')
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if request.method == 'POST':
        Reply.objects.create(
            post=post,
            author=request.user.username,
            body=request.POST.get('body'),
            image=request.FILES.get('image')
        )
        return redirect('post_detail', post_id=post.id)
        
    return render(request, 'core/post_detail.html', {'post': post})
@login_required(login_url='login')
def metrics_page(request):
    if request.method == 'POST':
        Metric.objects.create(
            player_name=request.POST.get('player_name'),
            score=request.POST.get('score'),
            matches_played=request.POST.get('matches_played')
        )
        return redirect('metrics_page')
        
    metrics_list = Metric.objects.all().order_by('-score')
    return render(request, 'core/metrics_page.html', {'metrics_list': metrics_list})