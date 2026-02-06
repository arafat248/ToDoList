from rest_framework import serializers
from app.models import ToDoList

class ToDoList_Serial(serializers.ModelSerializer):
    class Meta:
        model = ToDoList
        fields = '__all__'