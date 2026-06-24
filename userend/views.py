from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView
from .models import UserModel
from .serializers import UserSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerPermission

class UserListView(ListAPIView):
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated,)
    def get_queryset(self):
        user = self.request.user
        return UserModel.objects.filter(user=self.request.user)
    
class UserListApiView(CreateAPIView):
    queryset = UserModel.objects.all() 
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated,)

class UserDetailApiView(RetrieveAPIView):
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer
    permission_classes = (IsAuthenticated, IsOwnerPermission)

    def get_queryset(self):
        return UserModel.objects.filter(user=self.request.user)



# Create your views here.
