from django.urls import path
from apps.core import views as core_views

urlpatterns = [
    path('', core_views.welcome_view, name='welcome'),
    path('news/', core_views.news_page, name='news_page'),
    path('posts/', core_views.posts_page, name='posts_page'),
    path('metrics/', core_views.metrics_page, name='metrics_page'),
    path('posts/<int:post_id>/', core_views.post_detail, name='post_detail'),
    
    path('metrics/', core_views.metrics_page, name='metrics_page'),
]