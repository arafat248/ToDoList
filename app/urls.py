from rest_framework.routers import DefaultRouter
from app.views import ToDoList_View

router = DefaultRouter()

router.register('todos', ToDoList_View, basename= 'todo')

urlpatterns = router.urls