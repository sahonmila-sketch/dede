from django.urls import path
from .views import UserListApiView, UserDetailApiView, UserListView

urlpatterns = [
    path('users/', UserListApiView.as_view()),
    path('users/<int:pk>/', UserDetailApiView.as_view()),
    path('users/list/', UserListView.as_view()),
]