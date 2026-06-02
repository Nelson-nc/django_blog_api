from django.urls import path
from . import views

urlpatterns = [
    path("posts/", views.post_list),
    path("posts/post/", views.post_create),
    path("posts/post/<int:post_pk>/", views.post_detail),
    path("posts/post/<int:post_pk>/update/", views.post_update),
    path("posts/post/<int:post_pk>/delete/", views.post_delete),
    path("posts/post/<int:post_pk>/comment/", views.comment_onpost),
    path("posts/post/<int:post_pk>/comment/<int:comment_pk>/update/", views.update_comment),
    path("posts/post/<int:post_pk>/comment/<int:comment_pk>/delete/", views.delete_comment),
]
