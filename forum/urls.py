from django.urls import path
from . import views

app_name = 'forum'
urlpatterns = [
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/<int:category_id>/', views.TopicListView.as_view(), name='topic_by_category'),
    path('create/', views.TopicCreateView.as_view(), name='topic_create'),
    path('topic/<int:pk>/', views.TopicDetailView.as_view(), name='topic_detail'),
    path('topic/<int:topic_id>/message/', views.MessageCreateView.as_view(), name='add_message'),
] 