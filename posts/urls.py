from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    # Список постів та головна сторінка
    path('', views.PostListView.as_view(), name='post_list'),

    
    # Створення поста
    path('create/', views.PostCreateView.as_view(), name='post_create'),
    
    # Деталі, редагування, видалення поста
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('post/<int:pk>/edit/', views.PostUpdateView.as_view(), name='post_update'),
    path('post/<int:pk>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
    
    # Коментарі
    path('post/<int:pk>/comment/', views.CommentCreateView.as_view(), name='add_comment'),
    #path('comment/<int:pk>/edit/', views.CommentUpdateView.as_view(), name='comment_update'),
    #path('comment/<int:pk>/delete/', views.CommentDeleteView.as_view(), name='comment_delete'),
    
    # Лайки
    path('post/<int:pk>/like/', views.LikePostView.as_view(), name='like_post'),
    
    
    
 
]