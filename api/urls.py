from django.urls import path
from .views import post_list_create, post_get_update_delete

urlpatterns = [
    path("posts/", post_list_create),
    path("posts/<int:post_pk>/", post_get_update_delete),
]
