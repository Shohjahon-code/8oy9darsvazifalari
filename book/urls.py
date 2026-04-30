from rest_framework.routers import SimpleRouter, DefaultRouter
from .views import BookViewSet, CommentViewSet


router = SimpleRouter()
router.register('book', BookViewSet)
router.register('comment', CommentViewSet)

urlpatterns = router.urls