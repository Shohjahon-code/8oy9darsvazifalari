from rest_framework.viewsets import ModelViewSet


from .models import Book, Comment
from .serializers import BookSerializer, CommentSerializer



class BookViewSet(ModelViewSet):
    # queryset = Book.objects.all().prefetch_related('comment').select_related('comment').only('id', 'name', 'title', 'author', 'comment')
    queryset = Book.objects.all().prefetch_related('comment').select_related('comment').defer('page')

    serializer_class = BookSerializer
    






class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()

    def get_serializer_class(self):
        if self.kwargs.get('pk'):
           return CommentSerializer
        else:
            raise Exception('xato')
           
