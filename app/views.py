from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from app.serializer import ToDoList_Serial
from app.models import ToDoList

# Create your views here.
class ToDoList_View(ModelViewSet):
    queryset = ToDoList.objects.all()
    serializer_class = ToDoList_Serial
