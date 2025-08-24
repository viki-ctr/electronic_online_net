from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ContactViewSet, HomeView, NetworkNodeViewSet, ProductViewSet, RegisterView, UserProfileView

router = DefaultRouter()
router.register(r"network-nodes", NetworkNodeViewSet)
router.register(r"contacts", ContactViewSet)
router.register(r"products", ProductViewSet)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("api/register/", RegisterView.as_view(), name="register"),
    path("api/profile/", UserProfileView.as_view(), name="profile"),
    path("api/", include(router.urls)),
]
