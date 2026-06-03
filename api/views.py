from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Post
from .serializers import PostSerializer, CommentSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def post_list(request):
    posts = Post.objects.all().order_by("-updated_on")
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)
    

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def post_create(request):
    request.data['author_id'] = request.user.pk
    serializer = PostSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def get_comment(post):
    comments = []
    for comment in post.comment.all():
        comments.append(CommentSerializer(comment).data)
    return comments


@api_view(['GET'])
@permission_classes([AllowAny])
def post_detail(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Exception as e:
        return Response(data={"message": "Post with that query do not exist"}, status=status.HTTP_404_NOT_FOUND)

    serializer = PostSerializer(post)
    data = dict(serializer.data)
    data["comments"] = get_comment(post)
    return Response(data, status=status.HTTP_200_OK)
    

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def post_update(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Exception as e:
        return Response(data={"message": "Post with that query do not exist"}, status=status.HTTP_404_NOT_FOUND)
    
    if post.pk != request.user.pk: # type: ignore
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    serializer = PostSerializer(post, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def post_delete(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Exception as e:
        return Response(data={"message": "Post with that query do not exist"}, status=status.HTTP_404_NOT_FOUND)
    
    if post.pk != request.user.pk: # type: ignore
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    post.delete() # type: ignore
    return Response(status=status.HTTP_204_NO_CONTENT)


# ---------- COMMENT -----------


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def comment_onpost(request, post_pk):
    try:
        post = Post.objects.get(pk=post_pk)
    except Exception as e:
        return Response(data={"message": "Post with that query do not exist"}, status=status.HTTP_404_NOT_FOUND)
    
    request.data['post_id'] = post.pk
    request.data['author_id'] = request.user.pk

    serializer = CommentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_comment(request, post_pk, comment_pk):
    try:
        post = Post.objects.get(pk=post_pk)
        comment = post.comment.get(pk=comment_pk) # type: ignore
    except Exception as e:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if comment.author_id.pk != request.user.pk:
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    request.data['post_id'] = post.pk
    request.data['author_id'] = request.user.pk

    serializer = CommentSerializer(comment, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_comment(request, post_pk, comment_pk):
    try:
        comment = Post.objects.get(pk=post_pk).comment.get(pk=comment_pk) # type: ignore
    except Exception as e:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if comment.author_id.pk != request.user.pk:
        return Response(status=status.HTTP_403_FORBIDDEN)
    
    comment.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)