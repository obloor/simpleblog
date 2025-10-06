from rest_framework.routers import DefaultRouter
from blog.viewsets import CategoryViewSet, ProfileViewSet, CommentViewSet, PostViewSet

router = DefaultRouter()
router.register(r'category', CategoryViewSet)
router.register(r'post', PostViewSet)
router.register(r'comment', CommentViewSet)
router.register(r'profile', ProfileViewSet)
urlpatterns = router.urls
