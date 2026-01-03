from rest_framework import serializers
from .models import User, Task, Roles, TaskStatus

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password", "role", "company"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
            role=validated_data["role"],
            company=validated_data["company"]
        )
        return user


class ReporteeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        manager = self.context["request"].user
        return User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
            role=Roles.REPORTEE,
            company=manager.company
        )


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ["company", "created_by"]

    def create(self, validated_data):
        user = self.context["request"].user
        validated_data["company"] = user.company
        validated_data["created_by"] = user
        return super().create(validated_data)
