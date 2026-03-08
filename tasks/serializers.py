from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Serializer for Task model
    """
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'completed', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_title(self, value):
        """
        Validate that title is not empty
        """
        if not value.strip():
            raise serializers.ValidationError("Title cannot be empty.")
        return value


class TaskCreateSerializer(serializers.ModelSerializer):
    """
    Serializer for creating tasks
    """
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']


class TaskListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing tasks with minimal information
    """
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'completed', 'created_at', 'updated_at']