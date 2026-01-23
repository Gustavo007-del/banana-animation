from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from . import views

router = DefaultRouter()
router.register(r'markets', views.MarketViewSet, basename='market')
router.register(r'market-items', views.MarketItemViewSet, basename='marketitem')
router.register(r'farmer-profiles', views.FarmerProfileViewSet, basename='farmerprofile')
router.register(r'users', views.UserViewSet, basename='user')

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', obtain_auth_token, name='api_token_auth'),
]
