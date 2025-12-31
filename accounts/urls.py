from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterAPI, ViewAPI

urlpatterns = [
    path('register/',RegisterAPI.as_view(), name='register'),
    path('View/',ViewAPI.as_view(), name='View'),
    path('login/',TokenObtainPairView.as_view(), name= 'login'),
    path('token/refresh',TokenRefreshView.as_view(), name= 'refresh_token'),
]
