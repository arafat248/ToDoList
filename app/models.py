from django.db import models

# Create your models here.
class ToDoList(models.Model):
    Title = models.CharField(max_length=50)
    Descriptions = models.TextField()
    Completed = models.BooleanField(default=False)
    Created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.Title