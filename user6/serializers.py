from  rest_framework import serializers
from .models import UserModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:     
        model = UserModel
        fields = ('id', 'name6', 'surname6', 'age6')


    def create(self, validated_data):
        user = self.context['request'].user
        return UserModel.objects.create(user=user, **validated_data)