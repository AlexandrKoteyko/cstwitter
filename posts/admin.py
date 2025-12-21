from django.contrib import admin
from .models import Post, Comment, Hashtag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('author', 'content_preview', 'media_type', 'is_pinned', 'created_at')
    list_filter = ('media_type', 'is_pinned', 'created_at')
    search_fields = ('content', 'author__username')
    filter_horizontal = ('hashtags',)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'content_preview', 'post', 'created_at')
    search_fields = ('content', 'author__username')

@admin.register(Hashtag)
class HashtagAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)