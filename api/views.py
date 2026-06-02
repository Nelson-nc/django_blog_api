from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Post
from .serializers import PostSerializer


@api_view(['GET', 'POST'])
@permission_classes([AllowAny, IsAuthenticated])
def post_list_create(request):
    if request.method == 'get':
        posts = Post.objects.all().order_by("-updated_on")
        serializer = PostSerializer(posts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'post':
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([AllowAny, IsAuthenticated])
def post_get_update_delete(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Exception as e:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'get':
        serializer = PostSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'put':
        serializer = PostSerializer(post, data=request.data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'delete':
        post.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    
