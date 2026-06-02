from django.contrib import admin
from .models import Post, Comment


class PostAdmin(admin.ModelAdmin):
    model = Post
    fields = ['title', 'body', 'author_id']
    readonly_fields = ['id', 'created_on', 'updated_on', 'comment']
    list_display = ['id', 'title', 'created_on', 'updated_on', 'author_id']
    list_display_links = ['title']
    list_filter = ['created_on', 'updated_on', 'author_id']
    search_fields = ['id','title', 'body']


class CommentAdmin(admin.ModelAdmin):
    model = Comment
    fields = ['post_id', 'body', 'author_id']
    readonly_fields = ['id', 'created_on', 'updated_on']
    list_display = ['id', 'post_id','created_on', 'updated_on', 'author_id']
    list_display_links = ['id', 'post_id',]
    list_filter = ['post_id', 'created_on', 'updated_on', 'author_id']
    search_fields = ['id', 'body']


admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentAdmin)