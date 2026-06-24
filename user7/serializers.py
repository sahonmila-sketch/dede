from rest_framework import serializers
from .models import UserModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = ('id', 'name7', 'surname7', 'age7')

    def create(self, validated_data):
        user = self.context['request'].user
        return UserModel.objects.create(user=user, **validated_data)